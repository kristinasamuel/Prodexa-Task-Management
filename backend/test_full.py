print('Testing Backend Database Connection...')  
import sys  
sys.path.insert(0, '.')  
from dotenv import load_dotenv  
load_dotenv()  
from sqlmodel import SQLModel, Session, create_engine, select  
import os  
DATABASE_URL = os.getenv('DATABASE_URL')  
print(f'DATABASE_URL: {DATABASE_URL[:50] if DATABASE_URL else "NOT FOUND"}...')  
engine = create_engine(DATABASE_URL)  
print('Creating tables...')  
SQLModel.metadata.create_all(bind=engine)  
print('SUCCESS: Tables created!')  
from src.models.user_model import User  
from src.models.task_model import Task  
from src.models.conversation_model import Conversation, Message  
from src.models.tag_model import Tag  
with Session(engine) as session:  
    users = session.exec(select(User)).all()  
    tasks = session.exec(select(Task)).all()  
    convs = session.exec(select(Conversation)).all()  
    msgs = session.exec(select(Message)).all()  
    tags = session.exec(select(Tag)).all()  
    print(f'Users: {len(users)}')  
    print(f'Tasks: {len(tasks)}')  
    print(f'Conversations: {len(convs)}')  
    print(f'Messages: {len(msgs)}')  
    print(f'Tags: {len(tags)}')  
print('ALL TESTS PASSED!') 
