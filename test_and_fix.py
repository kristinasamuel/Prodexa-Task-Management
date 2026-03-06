"""
Comprehensive test to diagnose and fix the tasks issue
"""
import requests
import json
import sqlite3
from datetime import datetime

DB_PATH = "backend/todo_backend.db"
API_BASE = "http://127.0.0.1:8000"

print("=" * 70)
print("TASKS DEBUG AND FIX SCRIPT")
print("=" * 70)

# Step 1: Check database
print("\n1. CHECKING DATABASE...")
print("-" * 70)
try:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get users
    cursor.execute("SELECT id, clerk_id, email FROM user")
    users = cursor.fetchall()
    print(f"   Found {len(users)} users:")
    for u in users:
        print(f"   - ID: {u[0]}, Clerk ID: {u[1]}, Email: {u[2]}")
    
    # Get tasks
    cursor.execute("SELECT id, title, user_id, completed FROM task")
    tasks = cursor.fetchall()
    print(f"   Found {len(tasks)} tasks:")
    for t in tasks:
        status = "[X]" if t[3] else "[ ]"
        title = t[1][:50] if t[1] else "No title"
        user = t[2][:30] if t[2] else "No user"
        print(f"   - {status} {title} (User: {user}...)")
    
    conn.close()
except Exception as e:
    print(f"   ❌ Database error: {e}")

# Step 2: Check backend
print("\n2. CHECKING BACKEND API...")
print("-" * 70)
try:
    response = requests.get(f"{API_BASE}/", timeout=5)
    print(f"   ✅ Backend is running (Status: {response.status_code})")
except Exception as e:
    print(f"   ❌ Backend not responding: {e}")
    print("\n   START THE BACKEND FIRST:")
    print("   cd backend && python -m uvicorn src.main:app --reload")
    exit(1)

# Step 3: Instructions for manual testing
print("\n3. MANUAL TEST IN BROWSER")
print("-" * 70)
print("""
   Open your browser at http://localhost:3000 and follow these steps:
   
   A. SIGN IN to your Clerk account
   
   B. OPEN DEVTOOLS (F12) -> CONSOLE tab
   
   C. PASTE THIS CODE and press Enter:
""")

browser_code = """
// === COPY FROM HERE ===
(async () => {
  console.log('=== GETTING CLERK INFO ===');
  console.log('User:', window.Clerk?.user);
  console.log('Session:', window.Clerk?.session);
  
  const token = await window.Clerk?.session?.getToken();
  console.log('\\n=== TOKEN ===');
  console.log('Token:', token ? token.substring(0, 50) + '...' : 'NONE');
  
  if (token) {
    console.log('\\n=== TESTING API ===');
    
    // Test 1: Get tasks
    fetch('http://127.0.0.1:8000/api/tasks', {
      headers: { 'Authorization': 'Bearer ' + token }
    })
    .then(r => {
      console.log('Get Tasks Status:', r.status);
      return r.json();
    })
    .then(data => {
      console.log('Tasks:', data);
      console.log('Task count:', Array.isArray(data) ? data.length : 'ERROR');
    })
    .catch(e => console.error('Get Tasks Error:', e));
    
    // Test 2: Add task
    setTimeout(() => {
      fetch('http://127.0.0.1:8000/api/tasks', {
        method: 'POST',
        headers: { 
          'Authorization': 'Bearer ' + token,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          title: 'Test from console ' + new Date().toLocaleTimeString(),
          description: 'Testing API directly',
          priority: 'medium'
        })
      })
      .then(r => {
        console.log('Add Task Status:', r.status);
        return r.json();
      })
      .then(data => {
        console.log('Task created:', data);
      })
      .catch(e => console.error('Add Task Error:', e));
    }, 1000);
  }
})();
// === TO HERE ===
"""

print(browser_code)

print("""
   D. CHECK THE CONSOLE OUTPUT:
      - If you see "Get Tasks Status: 200" and tasks listed → API is working!
      - If you see "Get Tasks Status: 401" → Token issue
      - If you see "Get Tasks Status: 404" → User not found in database
      - If you see network error → Backend not running
   
   E. SHARE THE OUTPUT with me for further debugging
""")

# Step 4: Direct database test
print("\n4. DIRECT DATABASE INSERT TEST")
print("-" * 70)
print("""
   If the API tests fail, we can manually insert a test task directly.
   
   Do you want to insert a test task directly into the database?
   This will help us verify if the issue is with the API or the database.
""")

response = input("   Insert test task? (y/n): ").strip().lower()
if response == 'y':
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Get the first Clerk user
        cursor.execute("SELECT id, clerk_id FROM user WHERE clerk_id IS NOT NULL LIMIT 1")
        user = cursor.fetchone()
        
        if user:
            user_id = user[1]  # Use clerk_id
            task_id = f"test_{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            cursor.execute("""
                INSERT INTO task (id, title, description, completed, priority, user_id, due_date, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                task_id,
                "Test task from debug script",
                "This task was inserted directly into the database for testing",
                0,
                "medium",
                user_id,
                None,
                datetime.now().isoformat(),
                datetime.now().isoformat()
            ))
            
            conn.commit()
            conn.close()
            
            print(f"   ✅ Test task inserted for user: {user_id}")
            print(f"   Task ID: {task_id}")
            print("\n   Now refresh your browser and check if the task appears!")
        else:
            print("   ❌ No Clerk user found in database")
    except Exception as e:
        print(f"   ❌ Error inserting task: {e}")

print("\n" + "=" * 70)
print("NEXT STEPS:")
print("=" * 70)
print("""
1. Run the browser console test above
2. Share the output with me
3. I'll help you fix the specific issue based on the results
""")
