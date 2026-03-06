"""
Final comprehensive delete test with detailed error reporting
"""
import requests
import json
import sys

API_BASE = "http://127.0.0.1:8000"

print("=" * 80)
print(" " * 20 + "DELETE TASK - COMPREHENSIVE TEST")
print("=" * 80)

# Get token
print("\n📱 GET YOUR CLERK TOKEN:")
print("   1. Open http://localhost:3000")
print("   2. Sign in")
print("   3. Press F12 -> Console")
print("   4. Run: await window.Clerk?.session?.getToken()")
print("   5. Copy the token\n")

token = input("Enter Clerk token: ").strip()

if not token:
    print("\n❌ ERROR: Token required!")
    sys.exit(1)

headers = {"Authorization": f"Bearer {token}"}

# Step 1: Get tasks
print("\n" + "=" * 80)
print("STEP 1: Getting your tasks...")
print("=" * 80)

response = requests.get(f"{API_BASE}/api/tasks", headers=headers, timeout=10)
print(f"\nHTTP Status: {response.status_code}")

if response.status_code != 200:
    print(f"❌ ERROR: Failed to get tasks")
    print(f"Response: {response.text[:200]}")
    sys.exit(1)

tasks = response.json()
print(f"✅ Found {len(tasks)} task(s):")

for i, task in enumerate(tasks, 1):
    status = "✓" if task.get('completed') else "○"
    task_id = task.get('id', 'unknown')
    title = task.get('title', 'No title')
    print(f"   {i}. [{status}] {title}")
    print(f"      ID: {task_id}")

if not tasks:
    print("\n⚠️  No tasks to delete. Add a task first!")
    sys.exit(0)

# Step 2: Try to delete
print("\n" + "=" * 80)
print("STEP 2: Attempting to delete task 1...")
print("=" * 80)

task_to_delete = tasks[0]
task_id = task_to_delete['id']
print(f"\nDeleting task ID: {task_id}")
print(f"Task title: {task_to_delete['title']}")

response = requests.delete(f"{API_BASE}/api/tasks/{task_id}", headers=headers, timeout=10)

print(f"\nHTTP Status: {response.status_code}")

if response.status_code == 204:
    print("\n✅✅✅ DELETE SUCCESSFUL! ✅✅✅")
    print("Task has been deleted from database")
elif response.status_code == 404:
    print("\n❌ ERROR 404: Task not found or doesn't belong to you")
    print(f"Response: {response.text}")
elif response.status_code == 500:
    print("\n❌ ERROR 500: Internal server error")
    print(f"Response: {response.text}")
    print("\n⚠️  Check backend terminal for detailed error logs!")
else:
    print(f"\n❌ ERROR {response.status_code}")
    print(f"Response: {response.text[:300]}")

# Step 3: Verify
print("\n" + "=" * 80)
print("STEP 3: Verifying deletion...")
print("=" * 80)

response = requests.get(f"{API_BASE}/api/tasks", headers=headers, timeout=10)
if response.status_code == 200:
    tasks = response.json()
    print(f"✅ Found {len(tasks)} task(s) remaining:")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task.get('completed') else "○"
        title = task.get('title', 'No title')
        print(f"   {i}. [{status}] {title}")
    
    if len(tasks) == 0:
        print("\n🎉 All tasks deleted successfully!")
else:
    print(f"❌ Error getting tasks: {response.status_code}")

print("\n" + "=" * 80)
print("TEST COMPLETE")
print("=" * 80)

print("\n📋 NEXT STEPS:")
print("   - If delete worked: Great! The fix is successful!")
print("   - If delete failed:")
print("     1. Check backend terminal for error logs")
print("     2. Check browser console (F12) for frontend errors")
print("     3. Share the error message with me")
