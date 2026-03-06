import os
import sys
from sqlmodel import Session, select, delete
import logging

# Add the project root to the Python path
sys.path.append(os.path.join(os.getcwd(), "backend"))

from src.models.user_model import User
from src.models.task_model import Task, TaskTagLink
from src.models.conversation_model import Conversation, Message
from src.database.database import sync_engine

def reset_db():
    print("Resetting database tables to apply new schema changes...")
    engine = sync_engine
    with Session(engine) as session:
        try:
            # Delete in order to respect foreign keys
            session.exec(delete(TaskTagLink))
            session.exec(delete(Task))
            session.exec(delete(Message))
            session.exec(delete(Conversation))
            session.exec(delete(User))
            
            session.commit()
            print("Successfully cleared User, Task, and Conversation tables.")
            print("Now restart your backend and log in again.")
        except Exception as e:
            session.rollback()
            print(f"Error resetting database: {e}")

if __name__ == "__main__":
    reset_db()
