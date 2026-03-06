#!/usr/bin/env python3
"""
Simple test to verify database connectivity and task creation
"""

import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from sqlmodel import SQLModel, create_engine, Session, select
from src.models.task_model import Task, TaskCreate
from src.models.user_model import User
from src.services.task_service import TaskService
from datetime import datetime
import uuid

def test_database_connectivity():
    """Test database connectivity and basic operations"""
    print("Testing database connectivity...")

    # Get the database URL from environment variable
    database_url = os.getenv("DATABASE_URL", "sqlite:///./todo_backend.db")
    print(f"Using database URL: {database_url}")

    # Create engine with the specific database URL
    if database_url.startswith("postgresql"):
        # For PostgreSQL, remove problematic parameters for sync operations
        temp_url = database_url
        if "channel_binding=" in temp_url or "sslmode=" in temp_url:
            import urllib.parse
            parsed = urllib.parse.urlparse(temp_url)
            query_params = urllib.parse.parse_qs(parsed.query)

            # Remove problematic parameters
            params_to_remove = ['channel_binding']
            for param in params_to_remove:
                if param in query_params:
                    del query_params[param]

            # Reconstruct URL without problematic parameters
            new_query = urllib.parse.urlencode(query_params, doseq=True)
            temp_url = urllib.parse.urlunparse((
                parsed.scheme, parsed.netloc, parsed.path,
                parsed.params, new_query, parsed.fragment
            ))
        engine = create_engine(temp_url)
    else:
        engine = create_engine(database_url)

    print("Testing basic database operations...")

    # Create a session and test basic operations
    with Session(engine) as session:
        # Test 1: Check if we can query users
        try:
            user_count = session.exec(select(User)).all()
            print(f"[SUCCESS] Successfully queried users table, found {len(user_count)} users")

            # Show the admin user we created
            admin_users = session.exec(select(User).where(User.email == "admin@example.com")).all()
            for user in admin_users:
                print(f"  Admin user: {user.email} (ID: {user.id})")
        except Exception as e:
            print(f"[ERROR] Failed to query users: {e}")

        # Test 2: Check if we can query tasks
        try:
            task_count = session.exec(select(Task)).all()
            print(f"[SUCCESS] Successfully queried tasks table, found {len(task_count)} tasks")
        except Exception as e:
            print(f"[ERROR] Failed to query tasks: {e}")

        # Test 3: Try to create a test user if one doesn't exist
        try:
            test_user = User(
                email="test@example.com",
                clerk_id="test_clerk_id",
                username="testuser",
                password_hash="test_password_hash",
                is_active=True,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )

            # Try to add the test user
            existing_test_user = session.exec(select(User).where(User.email == "test@example.com")).first()
            if not existing_test_user:
                session.add(test_user)
                session.commit()
                session.refresh(test_user)
                print(f"[SUCCESS] Created test user with ID: {test_user.id}")
            else:
                test_user = existing_test_user
                print(f"[SUCCESS] Using existing test user with ID: {test_user.id}")

        except Exception as e:
            print(f"[ERROR] Failed to create test user: {e}")

        # Test 4: Try to create a task using TaskService
        try:
            task_data = TaskCreate(
                title="Test Task from DB Connectivity Script",
                description="This is a test task to verify database connectivity",
                completed=False
            )

            created_task = TaskService.create_task(session, task_data, str(test_user.id))
            print(f"[SUCCESS] Successfully created task: '{created_task.title}' with ID: {created_task.id}")

            # Clean up - delete the test task
            session.delete(created_task)
            session.commit()
            print("[SUCCESS] Cleaned up test task")

        except Exception as e:
            print(f"[ERROR] Failed to create task: {e}")

    print("\nDatabase connectivity test completed!")

if __name__ == "__main__":
    test_database_connectivity()