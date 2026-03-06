"""
Comprehensive test for AI Chatbot Task Operations
Tests: List, Add, Complete, and Delete tasks
"""
import requests
import json
import time

API_BASE = "http://127.0.0.1:8000"

def print_header(text):
    print("\n" + "=" * 70)
    print(text.center(70))
    print("=" * 70 + "\n")

def print_step(step_num, text):
    print(f"\n{'='*20} STEP {step_num}: {text} {'='*20}")

def get_token():
    """Get Clerk token from user"""
    print_header("GET CLERK TOKEN")
    print("1. Open http://localhost:3000")
    print("2. Sign in to your account")
    print("3. Press F12 -> Console tab")
    print("4. Run: await window.Clerk?.session?.getToken()")
    print("5. Copy the token\n")
    return input("Enter your Clerk token: ").strip()

def test_chat(token, message, description=""):
    """Send a message to the chatbot"""
    if description:
        print(f"\nSending: '{message}'")
        print(f"Description: {description}")
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    chat_request = {
        "message": message,
        "conversation_id": None
    }
    
    try:
        response = requests.post(
            f"{API_BASE}/api/chat",
            headers=headers,
            json=chat_request,
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            response_text = data.get('response', 'No response')
            print(f"Response: {response_text}")
            return data
        else:
            error_text = response.text[:200]
            print(f"Error: {error_text}")
            return None
    except Exception as e:
        print(f"Request failed: {e}")
        return None

def get_tasks(token):
    """Get all tasks"""
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
        response = requests.get(f"{API_BASE}/api/tasks", headers=headers, timeout=10)
        if response.status_code == 200:
            tasks = response.json()
            print(f"\n📋 Your tasks ({len(tasks)}):")
            if not tasks:
                print("   (No tasks)")
            for i, task in enumerate(tasks, 1):
                status = "✓" if task.get('completed') else "○"
                title = task.get('title', 'No title')
                desc = task.get('description', '')
                desc_str = f" - {desc}" if desc else ""
                print(f"   {i}. [{status}] {title}{desc_str}")
            return tasks
        else:
            print(f"Error: {response.status_code}")
            return []
    except Exception as e:
        print(f"Request failed: {e}")
        return []

def main():
    print_header("AI CHATBOT TASK OPERATIONS TEST")
    
    token = get_token()
    if not token:
        print("❌ Token required! Exiting...")
        return
    
    print("\n✅ Token received!")
    
    # Test 1: List current tasks
    print_step(1, "List Current Tasks")
    test_chat(token, "show my tasks", "Testing list tasks functionality")
    time.sleep(1)
    get_tasks(token)
    
    # Test 2: Add a new task
    print_step(2, "Add New Task")
    test_chat(token, "add a task to test delete functionality", "Testing add task via chatbot")
    time.sleep(1)
    tasks = get_tasks(token)
    
    # Test 3: Complete a task
    print_step(3, "Complete a Task")
    test_chat(token, "complete task 1", "Testing complete task functionality")
    time.sleep(1)
    get_tasks(token)
    
    # Test 4: Delete a task (the main test!)
    print_step(4, "Delete a Task (MAIN TEST)")
    print("Attempting to delete task 1...")
    result = test_chat(token, "delete task 1", "Testing DELETE task functionality")
    
    if result:
        response = result.get('response', '')
        if '✅' in response or 'deleted' in response.lower():
            print("\n✅ DELETE SUCCESSFUL!")
        elif 'error' in response.lower():
            print(f"\n❌ DELETE FAILED: {response}")
        else:
            print(f"\n❓ UNKNOWN RESULT: {response}")
    
    time.sleep(2)
    
    # Test 5: Verify deletion
    print_step(5, "Verify Deletion")
    tasks = get_tasks(token)
    
    # Test 6: Try to delete another task
    print_step(6, "Delete Another Task")
    test_chat(token, "delete task 2", "Testing delete task 2")
    time.sleep(1)
    get_tasks(token)
    
    # Summary
    print_header("TEST SUMMARY")
    print("✅ Test complete!")
    print("\nIf delete didn't work, please share:")
    print("1. The exact error message you saw")
    print("2. Backend logs (check the terminal where backend is running)")
    print("3. Number of tasks before and after delete attempt")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
