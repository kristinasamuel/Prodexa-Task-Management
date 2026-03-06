# AI Chatbot Multiple Commands Fix

## Problem
When user gives multiple commands in one message (e.g., "add task X and mark task 3 as completed"), the AI was only processing the first command and ignoring the rest.

## Solution

### 1. Updated AI Agent Instructions
The AI agent now has clear instructions to handle multiple commands:

```
CRITICAL: User may give MULTIPLE commands in one message. You MUST extract ALL of them.

FOR MULTIPLE COMMANDS:
Return each operation on a separate line:
TASK_OPERATION:ADD:{"user_id":"...","title":"buy milk","description":""}}
TASK_OPERATION:COMPLETE:{"user_id":"...","task_id":"3","completed":true}}
```

### 2. Enhanced Response Parser
The agent now:
- Splits AI response by newlines
- Processes EACH TASK_OPERATION command found
- Executes all operations sequentially
- Returns combined results

### 3. Command Parser Improvements
The parser detects multiple patterns:
- "add task X and mark task 3 as completed"
- "delete task 2, add task buy milk"
- "complete task 1 then delete task 3"

## Examples

### Single Command
**Input:** "delete task 2"
**Output:** ✅ Task 'buy groceries' has been deleted from your list

### Multiple Commands
**Input:** "add task Title: Check Messages and mark task 3 as completed"
**Output:**
```
✅ Task 'Check Messages' has been added to your list

✅ Task 'Buy Groceries' has been completed
```

### Complex Input
**Input:** "add task Title: Check Messages Description: Read and reply to important messages and mark task 3 as completed"

**Expected Output:**
```
✅ Task 'Check Messages' has been added to your list

✅ Task 'Buy Groceries' has been completed
```

## How It Works

1. **User sends message** → "add task X and mark task 3 as completed"

2. **Command Parser extracts** → 
   ```python
   [
     {"operation": "ADD", "title": "X"},
     {"operation": "COMPLETE", "task_id": "3"}
   ]
   ```

3. **AI Agent processes** → If parser found commands, execute them all directly

4. **If parser fails** → Send to AI with instructions to extract all operations

5. **AI returns** → Multiple TASK_OPERATION lines

6. **Agent executes all** → Runs each operation and combines results

## Testing

```bash
cd backend
.venv\Scripts\activate

# Test the parser
python -c "from src.utils.command_parser import extract_multiple_commands; print(extract_multiple_commands('add task X and mark task 3 as completed'))"
```

## Files Modified

1. `backend/ai_agent/agent.py` - Updated AI instructions and response parser
2. `backend/src/utils/command_parser.py` - Added "mark as completed" pattern

## Benefits

✅ Handles single commands efficiently
✅ Handles multiple commands in one message
✅ Clear AI instructions with examples
✅ Fallback to rule-based parsing for reliability
✅ Combined results shown to user
