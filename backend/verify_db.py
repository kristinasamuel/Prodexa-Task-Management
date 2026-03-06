from dotenv import load_dotenv  
load_dotenv()  
from sqlmodel import create_engine, text  
import os  
engine = create_engine(os.getenv('DATABASE_URL'))  
with engine.connect() as conn:  
    result = conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))  
    tables = result.fetchall()  
    print(f'Tables in Neon: {len(tables)}')  
    for t in tables:  
        print(f'  - {t[0]}') 
