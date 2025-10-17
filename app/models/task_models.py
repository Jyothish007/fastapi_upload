from pydantic import BaseModel, Field

class TaskBase(BaseModel):
    title: str = Field(..., example="Buy groceries")
    description: str = Field(..., example="Milk, eggs, and bread")
    completed: bool = Field(False, example=False)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: str = Field(None)
    description: str = Field(None)
    completed: bool = Field(None)

class TaskResponse(TaskBase):
    id: str
