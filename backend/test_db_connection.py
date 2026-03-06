#!/usr/bin/env python3
"""
Test script to check database connection
"""
import os
import sys
from dotenv import load_dotenv
from sqlmodel import create_engine, Session
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
import traceback

# Load environment variables
load_dotenv()

# Get database URL
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_backend.db")
print(f"Attempting to connect to database: {DATABASE_URL}")

try:
    # Create engine
    engine = create_engine(DATABASE_URL)

    # Test the connection
    with Session(engine) as session:
        result = session.exec(text("SELECT 1")).first()
        print("SUCCESS: Database connection successful!")
        print(f"Connection result: {result}")

except OperationalError as e:
    print(f"ERROR: OperationalError: {e}")
    print("\nFull traceback:")
    traceback.print_exc()

except Exception as e:
    print(f"ERROR: Error connecting to database: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    print(f"\nEnvironment variables loaded:")
    print(f"- DATABASE_URL: {'SET' if os.getenv('DATABASE_URL') else 'NOT SET'}")
    print(f"- Actual value: {repr(os.getenv('DATABASE_URL'))}")