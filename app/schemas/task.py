from pydantic import BaseModel

class TaskCreate(BaseModel):
    summary: str
    description: str | None = None
    status: str | None = 'todo'
    priority: int | None = 0
    user_id: int

class TaskOut(BaseModel):
    id: int
    summary: str
    description: str | None
    status: str
    priority: int
    user_id: int

    class Config:
        from_attributes = True