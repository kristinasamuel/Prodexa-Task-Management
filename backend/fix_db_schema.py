import os
import sys
from sqlmodel import SQLModel, Session, create_engine
import logging

# Add the project root to the Python path
sys.path.append(os.path.join(os.getcwd(), "backend"))

from src.database.database import sync_engine
from src.models.user_model import User
from src.models.task_model import Task, TaskTagLink
from src.models.tag_model import Tag
from src.models.conversation_model import Conversation, Message

def fix_schema():
    print("Connecting to Neon database...")
    engine = sync_engine
    
    print("Dropping all existing tables to apply new schema changes...")
    # This will remove everything so we can start fresh with the new 'clerk_email' column
    SQLModel.metadata.drop_all(engine)
    
    print("Recreating tables with new schema...")
    SQLModel.metadata.create_all(engine)
    
    print("\nSUCCESS: Database schema updated successfully!")
    print("You can now restart your backend server.")

if __name__ == "__main__":
    fix_schema()
