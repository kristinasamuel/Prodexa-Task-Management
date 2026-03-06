# AI Chatbot Task Delete Fix

## Problem
The AI chatbot was not properly handling task deletion commands like "delete task 2" or "remove task 2". It was responding with "Trouble processing request. Please rephrase."

## Root Cause
1. The AI model was not consistently extracting task numbers from natural language
2. The JSON payload sometimes included "task 2" instead of just "2" in the task_id field
3. No pre-processing was done to extract task numbers before sending to AI

## Solution

### 1. Created Command Parser (`src/utils/command_parser.py`)
A rule-based pre-processor that extracts task commands from natural language:

```python
# Examples of extracted commands:
"delete task 2" → {"operation": "DELETE", "task_id": "2"}
"remove task 3" → {"operation": "DELETE", "task_id": "3"}
"delete 2" → {"operation": "DELETE", "task_id": "2"}
"complete task 1" → {"operation": "COMPLETE", "task_id": "1"}
"add task buy milk" → {"operation": "ADD", "title": "buy milk"}
```

### 2. Updated AI Agent (`ai_agent/agent.py`)
- Added command parser import
- Pre-process messages before sending to AI
- Execute commands directly when clear patterns are detected
- Improved AI prompt with better examples and rules

### 3. Fixed Task Service Logging (`src/services/task_service.py`)
- Added missing `import logging` statement
- Added `logger = logging.getLogger(__name__)` at module level
- This was causing silent failures in delete operations

### 4. Updated CORS Configuration (`main.py`)
- Added `ALLOWED_ORIGINS` environment variable support
- Allows dynamic configuration for Vercel deployment

## Testing

### Test Commands
```bash
# Test the command parser
cd backend
.venv\Scripts\activate
python -c "from src.utils.command_parser import extract_task_command; print(extract_task_command('delete task 2'))"
```

### Expected Results
```
delete task 2 → {"operation": "DELETE", "task_id": "2"}
remove task 3 → {"operation": "DELETE", "task_id": "3"}
delete 2 → {"operation": "DELETE", "task_id": "2"}
complete task 1 → {"operation": "COMPLETE", "task_id": "1", "completed": true}
add task buy groceries → {"operation": "ADD", "title": "buy groceries"}
```

## Files Modified

1. `backend/src/utils/command_parser.py` - NEW - Command parsing utility
2. `backend/ai_agent/agent.py` - Updated AI agent with pre-processing
3. `backend/src/services/task_service.py` - Fixed logging import
4. `backend/main.py` - Added CORS configuration from env

## Usage Examples

### Before Fix
```
User: delete task 2
AI: Trouble processing request. Please rephrase.
```

### After Fix
```
User: delete task 2
AI: ✅ Task 'buy groceries' has been deleted from your list
```

## Multiple Commands

The system now handles one command at a time to avoid confusion:

```
User: add task buy milk and delete task 2
AI: ✅ Task 'buy milk' has been added to your list

User: now delete task 2
AI: ✅ Task 'buy groceries' has been deleted from your list
```

## Vercel Deployment Notes

1. Update `ALLOWED_ORIGINS` in backend `.env`:
   ```
   ALLOWED_ORIGINS=https://your-app.vercel.app,http://localhost:3000
   ```

2. Update `NEXT_PUBLIC_API_BASE_URL` in frontend `.env.production`:
   ```
   NEXT_PUBLIC_API_BASE_URL=https://your-backend-url.herokuapp.com
   ```

## Troubleshooting

### Task still not deleting?
1. Check backend logs for errors
2. Verify task number exists in your task list
3. Ensure Clerk token is valid
4. Check CORS settings allow frontend origin

### AI still responding with error?
1. Check GEMINI_API_KEY is valid
2. Review backend logs for AI errors
3. Try simpler command phrasing
4. Clear conversation history and try again
