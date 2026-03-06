from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid
from enum import Enum
from .tag_model import Tag, TaskTagLink, TagRead
from .user_model import User  # Import the User model

def generate_uuid():
    return str(uuid.uuid4())

class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    priority: Priority = Field(default=Priority.medium)
    due_date: Optional[datetime] = Field(default=None)

class Task(TaskBase, table=True):
    id: Optional[str] = Field(default_factory=generate_uuid, primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    tags: List[Tag] = Relationship(back_populates="tasks", link_model=TaskTagLink)
    user: Optional[User] = Relationship(back_populates="tasks")

class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: Optional[Priority] = Priority.medium
    due_date: Optional[datetime] = None
    tag_ids: List[str] = []

class TaskRead(TaskBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime
    tags: List[TagRead] = []

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[Priority] = None
    due_date: Optional[datetime] = None
    tag_ids: Optional[List[str]] = None

class TaskUpdateCompletion(SQLModel):
    completed: bool
