"""
Test script to add tasks via AI Chatbot API
"""
import requests
import json

# Configuration
API_BASE_URL = "http://127.0.0.1:8000"

# You need to get a valid Clerk token from your browser
# 1. Open browser DevTools (F12)
# 2. Go to Network tab
# 3. Refresh the page
# 4. Find any request to the API
# 5. Copy the Authorization header value (without "Bearer ")

CLERK_TOKEN = "YOUR_CLERK_TOKEN_HERE"  # Replace with actual token from browser

def test_chatbot_add_task():
    """Test adding a task through the chatbot"""
    
    # Replace this with your actual Clerk token from the browser
    if CLERK_TOKEN == "YOUR_CLERK_TOKEN_HERE":
        print("❌ ERROR: Please replace CLERK_TOKEN with your actual token from the browser")
        print("\nHow to get the token:")
        print("1. Open your app in browser (http://localhost:3000)")
        print("2. Sign in")
        print("3. Open DevTools (F12) -> Network tab")
        print("4. Refresh the page")
        print("5. Find any request to /api/tasks")
        print("6. Copy the Authorization header value (remove 'Bearer ' prefix)")
        print("7. Paste it in this script as CLERK_TOKEN")
        return
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {CLERK_TOKEN}"
    }
    
    # Test 1: Add a task via chatbot
    print("\n=== Test 1: Adding task via chatbot ===")
    chat_request = {
        "message": "add a task to test the chatbot integration",
        "conversation_id": None
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/chat",
            headers=headers,
            json=chat_request,
            timeout=30
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Chatbot request successful!")
        else:
            print(f"❌ Chatbot request failed: {response.text}")
            
    except requests.exceptions.Timeout:
        print("❌ Request timed out (30 seconds)")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
    
    # Test 2: Get tasks to verify
    print("\n=== Test 2: Fetching all tasks ===")
    try:
        response = requests.get(
            f"{API_BASE_URL}/api/tasks",
            headers=headers,
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        tasks = response.json()
        print(f"Number of tasks: {len(tasks)}")
        
        if tasks:
            print("\nYour tasks:")
            for i, task in enumerate(tasks, 1):
                status = "✓" if task.get('completed') else "○"
                print(f"  {i}. [{status}] {task.get('title')}")
        else:
            print("No tasks found")
            
    except Exception as e:
        print(f"❌ Error fetching tasks: {str(e)}")

if __name__ == "__main__":
    test_chatbot_add_task()
