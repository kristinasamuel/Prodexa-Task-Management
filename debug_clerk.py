"""
Debug script to check Clerk token and user
Run this in your browser console at http://localhost:3000
"""

print("""
=================================================================
BROWSER CONSOLE DEBUG SCRIPT
=================================================================

Copy and paste this ENTIRE script into your browser console
at http://localhost:3000 (after signing in):

-----------------------------------------------------------------
""")

print("""
// Step 1: Check Clerk object
console.log('=== CLERK DEBUG ===');
console.log('Clerk object exists:', !!window.Clerk);
console.log('Clerk user:', window.Clerk?.user);
console.log('Clerk session:', window.Clerk?.session);

// Step 2: Get token
(async () => {
  try {
    const token = await window.Clerk?.session?.getToken();
    console.log('=== TOKEN ===');
    console.log('Token exists:', !!token);
    console.log('Token (first 50 chars):', token ? token.substring(0, 50) + '...' : 'NONE');
    
    if (token) {
      // Step 3: Test API
      console.log('=== API TEST ===');
      
      // Test get tasks
      fetch('http://127.0.0.1:8000/api/tasks', {
        headers: { 'Authorization': 'Bearer ' + token }
      })
      .then(r => {
        console.log('Tasks API Status:', r.status);
        return r.json();
      })
      .then(data => {
        console.log('Tasks:', data);
        console.log('Number of tasks:', Array.isArray(data) ? data.length : 'NOT AN ARRAY');
      })
      .catch(e => console.error('Tasks API Error:', e));
      
      // Test add task
      fetch('http://127.0.0.1:8000/api/tasks', {
        method: 'POST',
        headers: { 
          'Authorization': 'Bearer ' + token,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          title: 'Test task from console ' + new Date().toLocaleTimeString(),
          description: 'Testing from browser console',
          priority: 'medium'
        })
      })
      .then(r => {
        console.log('Add Task API Status:', r.status);
        return r.json();
      })
      .then(data => {
        console.log('Task created:', data);
      })
      .catch(e => console.error('Add Task API Error:', e));
    }
  } catch (e) {
    console.error('Error getting token:', e);
  }
})();
""")

print("""
-----------------------------------------------------------------

After running the script:
1. Check the console output
2. Look for any errors
3. Share the output with me

=================================================================
""")
