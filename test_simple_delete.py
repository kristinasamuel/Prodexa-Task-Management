"""
Simple test to check if DELETE endpoint works
"""
import requests

API_BASE = "http://127.0.0.1:8000"

print("=" * 70)
print("SIMPLE DELETE API TEST")
print("=" * 70)

# Get token
print("\nGet your Clerk token from browser console:")
print("Run: await window.Clerk?.session?.getToken()")
token = input("\nEnter token: ").strip()

if not token:
    print("❌ No token provided")
    exit(1)

headers = {"Authorization": f"Bearer {token}"}

# Get tasks first
print("\n1. Getting tasks...")
response = requests.get(f"{API_BASE}/api/tasks", headers=headers)
print(f"   Status: {response.status_code}")
if response.status_code == 200:
    tasks = response.json()
    print(f"   Found {len(tasks)} tasks")
    for i, task in enumerate(tasks, 1):
        print(f"   {i}. {task['id']} - {task['title']}")
    
    if tasks:
        # Try to delete first task
        task_id = tasks[0]['id']
        print(f"\n2. Deleting task {task_id}...")
        response = requests.delete(f"{API_BASE}/api/tasks/{task_id}", headers=headers)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text[:200]}")
        
        # Get tasks again
        print("\n3. Getting tasks after delete...")
        response = requests.get(f"{API_BASE}/api/tasks", headers=headers)
        if response.status_code == 200:
            tasks = response.json()
            print(f"   Found {len(tasks)} tasks")
else:
    print(f"   Error: {response.text[:200]}")
