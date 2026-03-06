#!/usr/bin/env python3
"""
Script to initialize the database and create all tables
"""

import os
from sqlmodel import SQLModel, create_engine
from src.models.user_model import User
from src.models.task_model import Task
from src.models.conversation_model import Conversation, Message
from sqlmodel import Session

def initialize_database():
    """Initialize the database by creating all tables"""
    print("Initializing database...")

    # Get the database URL from environment variable
    database_url = os.getenv("DATABASE_URL", "sqlite:///./todo_backend.db")
    print(f"Using database URL: {database_url}")

    # Create engine with the specific database URL
    if database_url.startswith("postgresql"):
        # For PostgreSQL, remove problematic parameters for sync operations
        temp_url = database_url
        if "channel_binding=" in temp_url:
            import urllib.parse
            parsed = urllib.parse.urlparse(temp_url)
            query_params = urllib.parse.parse_qs(parsed.query)

            # Remove channel_binding parameter
            if 'channel_binding' in query_params:
                del query_params['channel_binding']

            # Reconstruct URL without problematic parameters
            new_query = urllib.parse.urlencode(query_params, doseq=True)
            temp_url = urllib.parse.urlunparse((
                parsed.scheme, parsed.netloc, parsed.path,
                parsed.params, new_query, parsed.fragment
            ))
        engine = create_engine(temp_url)
    else:
        engine = create_engine(database_url)

    # Create all tables
    print("Creating tables...")
    SQLModel.metadata.create_all(bind=engine)
    print("Tables created successfully!")

    # Verify tables were created
    from sqlalchemy import text
    with engine.connect() as conn:
        if "postgresql" in database_url:
            # PostgreSQL query
            result = conn.execute(text("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
            """))
        else:
            # SQLite query
            result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))

        tables = result.fetchall()
        print(f'Total tables in database: {len(tables)}')
        for table in tables:
            print(f'  - {table[0]}')

if __name__ == "__main__":
    initialize_database()