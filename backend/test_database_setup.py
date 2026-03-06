"""
Test script to verify database connection and check tables
"""
import os
import sys
from dotenv import load_dotenv

# Add the backend directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

# Get database URL
DATABASE_URL = os.getenv("DATABASE_URL")
print(f"Database URL: {DATABASE_URL[:50]}..." if DATABASE_URL else "DATABASE_URL not set!")

# Remove sslmode for sync engine
if DATABASE_URL and "sslmode=" in DATABASE_URL:
    import urllib.parse
    parsed = urllib.parse.urlparse(DATABASE_URL)
    query_params = urllib.parse.parse_qs(parsed.query)
    if 'sslmode' in query_params:
        del query_params['sslmode']
    new_query = urllib.parse.urlencode(query_params, doseq=True)
    DATABASE_URL = urllib.parse.urlunparse((
        parsed.scheme, parsed.netloc, parsed.path,
        parsed.params, new_query, parsed.fragment
    ))
    print(f"Cleaned Database URL: {DATABASE_URL[:50]}...")

if not DATABASE_URL:
    print("ERROR: DATABASE_URL not found in .env file")
    exit(1)

try:
    from sqlmodel import SQLModel, Session, select, create_engine
    from src.models.user_model import User
    from src.models.task_model import Task
    from src.models.conversation_model import Conversation, Message
    from src.models.tag_model import Tag

    # Create engine
    engine = create_engine(DATABASE_URL)
    print("\n[OK] Database connection successful!")
    
    # Check tables
    print("\nChecking tables...")
    
    with Session(engine) as session:
        # Check users
        users = session.exec(select(User)).all()
        print(f"[OK] Users table: {len(users)} users found")
        for user in users[:5]:  # Show first 5 users
            print(f"  - {user.id}: {user.email}")
        
        # Check tasks
        tasks = session.exec(select(Task)).all()
        print(f"[OK] Tasks table: {len(tasks)} tasks found")
        
        # Check conversations
        conversations = session.exec(select(Conversation)).all()
        print(f"[OK] Conversations table: {len(conversations)} conversations found")
        
        # Check messages
        messages = session.exec(select(Message)).all()
        print(f"[OK] Messages table: {len(messages)} messages found")
        
        # Check tags
        tags = session.exec(select(Tag)).all()
        print(f"[OK] Tags table: {len(tags)} tags found")
    
    print("\n[OK] All database checks passed!")
    
except Exception as e:
    print(f"\n[ERROR] Database connection failed: {str(e)}")
    print("\nTroubleshooting tips:")
    print("1. Check if DATABASE_URL in .env is correct")
    print("2. Ensure Neon database is accessible")
    print("3. Check network/firewall settings")
