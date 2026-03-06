"""
Quick fix test - Direct database delete
"""
import sqlite3
import sys

DB_PATH = "backend/todo_backend.db"

print("=" * 70)
print("DIRECT DATABASE DELETE TEST")
print("=" * 70)

# Connect to database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Show all tasks
print("\nCurrent tasks:")
cursor.execute("SELECT id, title, user_id FROM task")
tasks = cursor.fetchall()
for i, task in enumerate(tasks, 1):
    print(f"  {i}. ID: {task[0][:20]}... | User: {task[2][:30]}... | Title: {task[1]}")

if not tasks:
    print("  No tasks found")
    conn.close()
    exit(0)

# Ask which task to delete
print("\nWhich task to delete? (enter number)")
try:
    choice = int(input("> ").strip())
    if 1 <= choice <= len(tasks):
        task_to_delete = tasks[choice - 1][0]
        print(f"\nDeleting task {task_to_delete}...")
        
        # Delete task tags first
        cursor.execute("DELETE FROM tasktaglink WHERE task_id = ?", (task_to_delete,))
        
        # Delete task
        cursor.execute("DELETE FROM task WHERE id = ?", (task_to_delete,))
        conn.commit()
        
        print("✅ Task deleted successfully!")
        
        # Show remaining tasks
        print("\nRemaining tasks:")
        cursor.execute("SELECT id, title FROM task")
        tasks = cursor.fetchall()
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task[1]}")
    else:
        print("Invalid choice")
except ValueError:
    print("Please enter a number")
except Exception as e:
    print(f"Error: {e}")
    conn.rollback()
finally:
    conn.close()
