import google.generativeai as genai
import os
from typing import Dict, Any, List
import asyncio
import json

import sys
import os
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

try:
    from mcp_server.tools.task_operations import (
        execute_add_task, execute_list_tasks, execute_update_task,
        execute_complete_task, execute_delete_task, execute_get_user_info
    )
    logger.info("Successfully imported mcp_server.tools.task_operations")
except ImportError as e:
    logger.error(f"Failed to import mcp_server.tools.task_operations: {e}")
    # Define dummy functions as fallback
    def execute_add_task(params): return "Add task functionality not available"
    def execute_list_tasks(params): return "List tasks functionality not available"
    def execute_update_task(params): return "Update task functionality not available"
    def execute_complete_task(params): return "Complete task functionality not available"
    def execute_delete_task(params): return "Delete task functionality not available"
    def execute_get_user_info(params): return "Get user info functionality not available"
    logger.warning("Using fallback functions for task operations")
except Exception as e:
    logger.error(f"Unexpected error importing mcp_server.tools.task_operations: {e}")
    raise

# Import command parser for better task number extraction
try:
    from src.utils.command_parser import extract_task_command, extract_multiple_commands
    logger.info("Successfully imported command_parser")
except ImportError:
    logger.warning("command_parser not available, using basic extraction")
    def extract_task_command(msg): return None
    def extract_multiple_commands(msg): return []


class TodoChatAgent:
    _instance = None
    _model = None
    _api_available = False
    _api_error = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TodoChatAgent, cls).__new__(cls)
            cls._initialize_gemini()
        return cls._instance

    @classmethod
    def _initialize_gemini(cls):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            logger.error("GEMINI_API_KEY environment variable is required")
            cls._api_available = False
            cls._api_error = "GEMINI_API_KEY not found"
            return

        try:
            genai.configure(api_key=api_key)
            # Using gemini-1.5-flash as it's highly stable and extremely fast
            cls._model = genai.GenerativeModel('gemini-2.5-flash')
            cls._api_available = True
            logger.info("Gemini AI initialized successfully with gemini-2.5-flash")
        except Exception as e:
            logger.error(f"Failed to configure Gemini API: {e}")
            cls._api_available = False
            cls._api_error = str(e)

    async def process_message(self, user_id: str, message: str, conversation_history: List[Dict[str, str]] = None) -> str:
        """
        Process a user message and return an AI response
        """
        if conversation_history is None:
            conversation_history = []

        # Check if API is available
        if not self._api_available:
            return f"Sorry, I'm experiencing an issue with the AI service: {self._api_error or 'Configuration error'}. Please check your API key."

        # First, try to extract multiple commands using rule-based parsing
        all_commands = extract_multiple_commands(message)
        
        # If we found multiple commands, process ALL of them
        if all_commands and len(all_commands) > 0:
            logger.info(f"Extracted {len(all_commands)} commands: {all_commands}")
            
            results = []
            
            for command_info in all_commands:
                try:
                    if command_info.get('operation') == 'DELETE':
                        task_id = command_info.get('task_id')
                        # If we have a task number, use it directly
                        if task_id:
                            params = {"user_id": user_id, "task_id": task_id}
                            result = execute_delete_task(params)
                            results.append(result)
                        # If we only have a title, we need to find the task first
                        elif command_info.get('task_title'):
                            # List tasks to find the matching one
                            list_params = {"user_id": user_id, "status_filter": "all"}
                            tasks_response = execute_list_tasks(list_params)
                            results.append(f"Please specify task number. Tasks: {tasks_response}")
                    
                    elif command_info.get('operation') == 'COMPLETE':
                        task_id = command_info.get('task_id')
                        if task_id:
                            params = {"user_id": user_id, "task_id": task_id, "completed": True}
                            result = execute_complete_task(params)
                            results.append(result)
                    
                    elif command_info.get('operation') == 'ADD':
                        title = command_info.get('title', '')
                        if title:
                            params = {"user_id": user_id, "title": title, "description": ""}
                            result = execute_add_task(params)
                            results.append(result)
                    
                    elif command_info.get('operation') == 'LIST':
                        params = {"user_id": user_id, "status_filter": "all"}
                        result = execute_list_tasks(params)
                        results.append(result)
                        
                except Exception as e:
                    logger.error(f"Error executing command {command_info}: {e}")
                    results.append(f"Error: {str(e)}")
            
            # Combine all results with newlines
            if results:
                return "\n\n".join(results)
            else:
                return "No commands were executed."

        # Build conversation history
        history_text = ""
        for msg in conversation_history:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            history_text += f"{role.capitalize()}: {content}\n"

        # Create a prompt that guides the AI to recognize MULTIPLE task operations
        system_prompt = f"""You are an AI assistant for task management.

YOUR JOB: Extract task operations from user messages.

OPERATIONS:
- DELETE: "TASK_OPERATION:DELETE:{{"user_id":"{user_id}","task_id":"2"}}"
- ADD: "TASK_OPERATION:ADD:{{"user_id":"{user_id}","title":"task title","description":"task description"}}"
- COMPLETE: "TASK_OPERATION:COMPLETE:{{"user_id":"{user_id}","task_id":"3","completed":true}}"
- LIST: "TASK_OPERATION:LIST:{{"user_id":"{user_id}","status_filter":"all"}}"

RULES:
1. task_id must be ONLY a number: "1", "2", "3" (NOT "task 1")
2. For ADD, extract full title and description
3. Handle MULTIPLE commands - return each on separate line

EXAMPLES:
User: "delete task 3 and add task Title: Complete Work Description: Finish your pending work"
You:
TASK_OPERATION:DELETE:{{"user_id":"{user_id}","task_id":"3"}}
TASK_OPERATION:ADD:{{"user_id":"{user_id}","title":"Complete Work","description":"Finish your pending work"}}

User: "mark task 2 as completed"
You: TASK_OPERATION:COMPLETE:{{"user_id":"{user_id}","task_id":"2","completed":true}}

User: "delete 5"
You: TASK_OPERATION:DELETE:{{"user_id":"{user_id}","task_id":"5"}}

Return ONLY TASK_OPERATION commands."""

        # Combine system prompt, history, and current message
        full_prompt = f"{system_prompt}\n\nHistory:\n{history_text}\n\nUser: {message}\nAssistant:"

        try:
            # Generate content with optimized settings for speed and quality
            loop = asyncio.get_event_loop()
            generation_config = genai.types.GenerationConfig(
                temperature=0.3,
                max_output_tokens=500,  # Increased for multiple operations
                candidate_count=1
            )

            response = await loop.run_in_executor(None, lambda: self._model.generate_content(
                full_prompt,
                generation_config=generation_config,
                safety_settings={
                    "HARM_CATEGORY_HARASSMENT": "BLOCK_NONE",
                    "HARM_CATEGORY_HATE_SPEECH": "BLOCK_NONE",
                    "HARM_CATEGORY_SEXUALLY_EXPLICIT": "BLOCK_NONE",
                    "HARM_CATEGORY_DANGEROUS_CONTENT": "BLOCK_NONE",
                }
            ))

            # Extract the text response
            ai_response = response.text.strip() if response.text else "I'm sorry, I couldn't process that."

            logger.info(f"AI Response: {ai_response}")

            # Check if response contains multiple operations (one per line)
            if "TASK_OPERATION:" in ai_response:
                lines = ai_response.split("\n")
                results = []
                
                for line in lines:
                    line = line.strip()
                    if not line or not line.startswith("TASK_OPERATION:"):
                        continue
                    
                    if line.startswith("TASK_OPERATION:DELETE:"):
                        params_str = line[22:]
                        try:
                            params = json.loads(params_str)
                            result = execute_delete_task(params)
                            results.append(result)
                        except Exception as e:
                            logger.error(f"Error executing DELETE: {e}")
                            results.append(f"Error: {str(e)}")
                    
                    elif line.startswith("TASK_OPERATION:ADD:"):
                        params_str = line[19:]
                        try:
                            params = json.loads(params_str)
                            result = execute_add_task(params)
                            results.append(result)
                        except Exception as e:
                            logger.error(f"Error executing ADD: {e}")
                            results.append(f"Error: {str(e)}")
                    
                    elif line.startswith("TASK_OPERATION:COMPLETE:"):
                        params_str = line[24:]
                        try:
                            params = json.loads(params_str)
                            result = execute_complete_task(params)
                            results.append(result)
                        except Exception as e:
                            logger.error(f"Error executing COMPLETE: {e}")
                            results.append(f"Error: {str(e)}")
                    
                    elif line.startswith("TASK_OPERATION:LIST:"):
                        params_str = line[20:]
                        try:
                            params = json.loads(params_str)
                            result = execute_list_tasks(params)
                            results.append(result)
                        except Exception as e:
                            logger.error(f"Error executing LIST: {e}")
                            results.append(f"Error: {str(e)}")
                
                if results:
                    return "\n\n".join(results)
                else:
                    return "No operations were executed. Please try again."

            # Fallback for single operation format (backward compatibility)
            if ai_response.startswith("TASK_OPERATION:") or ai_response.startswith("USER_INFO_REQUEST:"):
                # Determine the operation type
                if ai_response.startswith("TASK_OPERATION:"):
                    parts = ai_response.split(":", 2)
                    if len(parts) >= 3:
                        op_type = parts[1]
                        params_str = parts[2]
                    else:
                        return "Trouble processing request. Please rephrase."
                elif ai_response.startswith("USER_INFO_REQUEST:"):
                    parts = ai_response.split(":", 1)
                    if len(parts) >= 2:
                        params_str = parts[1]
                        op_type = "USER_INFO"
                    else:
                        return "Trouble processing request. Please rephrase."

                try:
                    params = json.loads(params_str)

                    # Execute the appropriate operation
                    if op_type == "ADD":
                        result = execute_add_task(params)
                    elif op_type == "LIST":
                        result = execute_list_tasks(params)
                    elif op_type == "UPDATE":
                        result = execute_update_task(params)
                    elif op_type == "COMPLETE":
                        result = execute_complete_task(params)
                    elif op_type == "DELETE":
                        result = execute_delete_task(params)
                    elif op_type == "USER_INFO":
                        result = execute_get_user_info(params)
                    else:
                        result = f"Unknown operation: {op_type}"

                    return result

                except json.JSONDecodeError:
                    logger.error(f"Failed to parse AI response JSON: {params_str}")
                    return "Trouble processing request. Please rephrase."

            return ai_response

        except Exception as e:
            error_msg = str(e)
            # Check if it's an API key error
            if "403" in error_msg or "leaked" in error_msg.lower() or "invalid" in error_msg.lower():
                return f"Sorry, there's an issue with the AI service configuration. The API key may be invalid or has been reported as leaked. Please update your GEMINI_API_KEY in the environment variables."
            else:
                return f"Sorry, I encountered an error processing your request: {error_msg}"


# Async wrapper for the agent
async def process_user_message(user_id: str, message: str, conversation_history: List[Dict[str, str]] = None) -> str:
    agent = TodoChatAgent()
    return await agent.process_message(user_id, message, conversation_history)