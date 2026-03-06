"""
Test delete task functionality
"""
import requests
import json

API_BASE = "http://127.0.0.1:8000"

print("=" * 70)
print("TEST DELETE TASK VIA CHATBOT")
print("=" * 70)

# Get token from user
print("\n1. Get your Clerk token:")
print("   Open http://localhost:3000 -> Sign in -> F12 -> Console")
print("   Run: await window.Clerk?.session?.getToken()")
print("   Copy the token\n")

token = input("Enter your Clerk token: ").strip()

if not token:
    print("❌ Token required!")
    exit(1)

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# Step 1: Get current tasks
print("\n2. Getting your current tasks...")
response = requests.get(f"{API_BASE}/api/tasks", headers=headers, timeout=10)
if response.status_code == 200:
    tasks = response.json()
    print(f"   ✅ Found {len(tasks)} task(s):")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task.get('completed') else "○"
        print(f"   {i}. [{status}] {task.get('title')}")
else:
    print(f"   ❌ Error: {response.status_code}")
    print(f"   {response.text}")
    exit(1)

if len(tasks) == 0:
    print("\n   No tasks to delete. Please add a task first.")
    exit(0)

# Step 2: Test delete via chatbot
print("\n3. Testing delete via chatbot...")
print("   Sending: 'delete task 1'")

chat_request = {
    "message": "delete task 1",
    "conversation_id": None
}

response = requests.post(
    f"{API_BASE}/api/chat",
    headers=headers,
    json=chat_request,
    timeout=30
)

print(f"   Status: {response.status_code}")
if response.status_code == 200:
    data = response.json()
    print(f"   Response: {data.get('response', 'No response')[:200]}")
else:
    print(f"   Error: {response.text[:200]}")

# Step 3: Get tasks again to verify deletion
print("\n4. Getting tasks after deletion...")
response = requests.get(f"{API_BASE}/api/tasks", headers=headers, timeout=10)
if response.status_code == 200:
    tasks = response.json()
    print(f"   ✅ Found {len(tasks)} task(s):")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task.get('completed') else "○"
        print(f"   {i}. [{status}] {task.get('title')}")
    
    if len(tasks) == 0:
        print("\n   ✅ All tasks deleted successfully!")
else:
    print(f"   ❌ Error: {response.status_code}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
