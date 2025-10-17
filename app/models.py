from pydantic import BaseModel, Field
from typing import Optional, List


class TaskBase(BaseModel):
    title: str = Field(..., example="task title")
    description: Optional[str] = Field(None, example="description")
    completed: bool = Field(False, example=False)


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    completed: Optional[bool]


class TaskOut(TaskBase):
    id: str
    files: Optional[List[str]] = []


class Config:
    orm_mode = True


class FileMeta(BaseModel):
    url: str
    name: str
    size: int
    type: str
    task_id: Optional[str] = None