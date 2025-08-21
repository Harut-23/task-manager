from uuid import UUID
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from app.models.task import TaskStatus

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    status: TaskStatus = Field(default=TaskStatus.CREATED)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=1000)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[TaskStatus] = None

class TaskInDB(TaskBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID

class TaskResponse(TaskInDB):
    pass