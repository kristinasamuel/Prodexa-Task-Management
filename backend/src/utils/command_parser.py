import re
from typing import Optional, Tuple, List, Dict, Any


def extract_task_command(message: str) -> Optional[Dict[str, Any]]:
    """
    Pre-process user message to extract task-related commands.
    This helps the AI better understand task operations, especially for delete operations.

    Returns a dict with operation type and parameters if a task operation is detected.
    """
    message_lower = message.lower().strip()

    # Priority order: ADD > DELETE > COMPLETE > LIST
    # This prevents "complete" in task titles from being misinterpreted
    
    # Check for ADD operations FIRST (highest priority)
    if any(word in message_lower for word in ['add', 'create', 'new']):
        if 'add task' in message_lower or 'add a task' in message_lower or 'create task' in message_lower:
            # Extract the full task title after "add task"
            match = re.search(r'(?:add|create)\s+(?:a\s+)?task\s+(?:to\s+)?(.+)', message_lower)
            if match:
                title = match.group(1).strip()
                # Clean up common prefixes like "Title:"
                if title.startswith('title:'):
                    title = title[6:].strip()
                return {
                    'operation': 'ADD',
                    'title': title,
                    'description': ''
                }

    # Check for DELETE operations SECOND
    if any(word in message_lower for word in ['delete', 'remove', 'erase']):
        for pattern in [
            r'(?:delete|remove|erase)\s*(?:task\s*)?(\d+)',
            r'(?:delete|remove|erase)\s+(?:the\s+)?(?:task\s+)?["\']?([^"\']+)["\']?',
        ]:
            match = re.search(pattern, message_lower)
            if match:
                groups = match.groups()
                if groups[0] and groups[0].isdigit():
                    return {
                        'operation': 'DELETE',
                        'task_id': groups[0],
                        'task_title': None
                    }
                elif groups[0]:
                    return {
                        'operation': 'DELETE',
                        'task_id': None,
                        'task_title': groups[0].strip()
                    }

    # Check for COMPLETE operations THIRD (lowest priority to avoid false positives)
    # Only match if it's clearly a complete command (has "mark" or "task" followed by number)
    if any(word in message_lower for word in ['mark', 'complete task', 'finish task']):
        # More specific pattern - requires "mark task X" or "complete task X"
        match = re.search(r'(?:mark|complete)\s+(?:task\s+)?(\d+)\s+(?:as\s+)?(?:completed|done)', message_lower)
        if match:
            task_num = match.group(1)
            return {
                'operation': 'COMPLETE',
                'task_id': task_num,
                'completed': True
            }
        
        # Also match "complete task 1" without "as completed"
        match = re.search(r'(?:complete|finish)\s+task\s+(\d+)(?:\s|$)', message_lower)
        if match and 'add task' not in message_lower:  # Don't match if it's part of "add task"
            task_num = match.group(1)
            return {
                'operation': 'COMPLETE',
                'task_id': task_num,
                'completed': True
            }

    # Check for LIST operations
    if any(word in message_lower for word in ['list', 'show', 'get', 'my tasks']):
        if 'task' in message_lower:
            return {
                'operation': 'LIST',
                'status_filter': 'all'
            }

    return None


def extract_multiple_commands(message: str) -> List[Dict[str, Any]]:
    """
    Extract multiple commands from a single message.
    For example: "add task buy milk and delete task 2"
    """
    commands = []
    message_lower = message.lower()  # Define message_lower at function level
    
    # First, try to split by common patterns that indicate multiple operations
    # Look for patterns like "delete X and add Y" or "delete X, add Y"
    
    # Pattern 1: Split by "and" when it connects two task operations
    and_parts = re.split(r'\s+and\s+', message, flags=re.IGNORECASE)
    
    if len(and_parts) > 1:
        # Process each part separately
        for part in and_parts:
            command = extract_task_command(part.strip())
            if command:
                commands.append(command)
    
    # Pattern 2: If no "and" splits worked, try comma splits
    if not commands:
        comma_parts = re.split(r'\s*,\s*', message)
        if len(comma_parts) > 1:
            for part in comma_parts:
                command = extract_task_command(part.strip())
                if command:
                    commands.append(command)
    
    # Pattern 3: Try to detect multiple operations in the original message
    if not commands:
        # Look for delete operation followed by add operation
        delete_match = re.search(r'(delete|remove)\s+(?:task\s+)?(\d+|[^\s,]+)', message_lower)
        # Better pattern for add - capture everything after "add task"
        add_match = re.search(r'(add|create)\s+(?:task\s+)?(?:title:\s*)?(.+?)(?:\s+(?:and|then|,)|$)', message_lower, re.IGNORECASE)
        
        if delete_match and add_match:
            # Found both delete and add
            delete_part = delete_match.group(2)
            commands.append({
                'operation': 'DELETE',
                'task_id': delete_part if delete_part.isdigit() else None,
                'task_title': delete_part if not delete_part.isdigit() else None
            })
            
            add_title = add_match.group(2).strip()
            # Clean up common prefixes
            if add_title.startswith('title:'):
                add_title = add_title[6:].strip()
            commands.append({
                'operation': 'ADD',
                'title': add_title,
                'description': ''
            })
    
    # If no commands found, try the whole message
    if not commands:
        command = extract_task_command(message)
        if command:
            commands.append(command)
    
    return commands


def format_delete_command(user_id: str, task_id: str) -> str:
    """
    Format a delete command for the AI agent.
    """
    import json
    params = {
        "user_id": user_id,
        "task_id": task_id
    }
    return f"TASK_OPERATION:DELETE:{json.dumps(params)}"


def preprocess_message(user_id: str, message: str) -> Tuple[str, Optional[Dict[str, Any]]]:
    """
    Preprocess a message before sending to AI.
    Returns the (possibly modified) message and any extracted command info.
    """
    # Try to extract task commands
    command_info = extract_task_command(message)
    
    if command_info:
        # If we found a command, we can either:
        # 1. Pass it directly to the executor (bypass AI)
        # 2. Use it to guide the AI
        # For now, we'll just return the info for the AI to use
        return message, command_info
    
    return message, None

