"""
Manual test script to verify backend API is working
"""
import requests
import json

API_BASE_URL = "http://127.0.0.1:8000"

# Test with the user ID we know exists in the database
# We'll create a simple test by directly checking if the API responds

print("=" * 60)
print("BACKEND API HEALTH CHECK")
print("=" * 60)

# Test 1: Check if backend is running
print("\n1. Testing if backend is running...")
try:
    response = requests.get(f"{API_BASE_URL}/", timeout=5)
    print(f"   ✅ Backend is running! Status: {response.status_code}")
    print(f"   Response: {response.text[:100]}")
except Exception as e:
    print(f"   ❌ Backend not responding: {e}")
    print("\n   Please start the backend with:")
    print("   cd backend && python -m uvicorn src.main:app --reload")
    exit(1)

# Test 2: Check tasks endpoint without auth (should fail)
print("\n2. Testing /api/tasks without authentication...")
try:
    response = requests.get(f"{API_BASE_URL}/api/tasks", timeout=5)
    print(f"   Status: {response.status_code}")
    if response.status_code == 401:
        print(f"   ✅ Correctly requires authentication")
    else:
        print(f"   Response: {response.text[:200]}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: Check auth endpoint
print("\n3. Testing /auth/me endpoint...")
try:
    response = requests.get(f"{API_BASE_URL}/auth/me", timeout=5)
    print(f"   Status: {response.status_code}")
    if response.status_code == 401:
        print(f"   ✅ Correctly requires authentication")
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 60)
print("INSTRUCTIONS TO TEST WITH YOUR USER:")
print("=" * 60)
print("""
1. Open your browser at http://localhost:3000
2. Sign in with your Clerk account
3. Open DevTools (F12) -> Console tab
4. Paste this code and press Enter:

   const token = await window.Clerk?.session?.getToken();
   console.log('CLERK_TOKEN:', token);
   console.log('USER:', window.Clerk?.user);

5. Copy the token and use it in the test below:
""")

print("\n" + "=" * 60)
print("NOW TEST WITH YOUR ACTUAL TOKEN:")
print("=" * 60)

token = input("\nEnter your Clerk token (or press Enter to skip): ").strip()

if token:
    headers = {"Authorization": f"Bearer {token}"}
    
    print("\n4. Testing /api/tasks with your token...")
    try:
        response = requests.get(f"{API_BASE_URL}/api/tasks", headers=headers, timeout=10)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            tasks = response.json()
            print(f"   ✅ Success! Found {len(tasks)} tasks")
            if tasks:
                print("\n   Your tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task.get('completed') else "○"
                    print(f"   {i}. [{status}] {task.get('title')}")
            else:
                print("   (No tasks found)")
        else:
            print(f"   ❌ Error: {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n5. Testing add task via /api/tasks...")
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/tasks",
            headers=headers,
            json={
                "title": "Test task from script",
                "description": "Testing API",
                "priority": "medium"
            },
            timeout=10
        )
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 201:
            task = response.json()
            print(f"   ✅ Task created successfully!")
            print(f"   ID: {task.get('id')}")
            print(f"   Title: {task.get('title')}")
        else:
            print(f"   ❌ Error: {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n6. Testing add task via chatbot /api/chat...")
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/chat",
            headers=headers,
            json={
                "message": "add a task to test the chatbot API",
                "conversation_id": None
            },
            timeout=30
        )
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Chatbot responded!")
            print(f"   Response: {data.get('response', 'No response')[:200]}")
        else:
            print(f"   ❌ Error: {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
else:
    print("\nSkipped token tests. Please get your token and run again.")

print("\n" + "=" * 60)
print("DONE")
print("=" * 60)
