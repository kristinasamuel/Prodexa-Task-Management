from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class UserBase(SQLModel):
    clerk_id: Optional[str] = Field(default=None, unique=True, index=True)
    email: Optional[str] = Field(default=None, unique=True, nullable=True)
    clerk_email: Optional[str] = Field(default=None, index=True)
    name: Optional[str] = Field(default=None)

class User(UserBase, table=True):
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    password: Optional[str] = Field(default=None, nullable=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})

    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="user")

class UserCreate(SQLModel):
    clerk_id: Optional[str] = None
    email: Optional[str] = None
    clerk_email: Optional[str] = None
    password: Optional[str] = None
    name: Optional[str] = None

class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

class UserLogin(SQLModel):
    email: str
    password: str
