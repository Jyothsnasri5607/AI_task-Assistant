from pydantic import BaseModel

class TaskRequest(BaseModel):
    title: str
    description: str | None = None
    due_date: str | None = None

class UserRequest(BaseModel):
    name: str
    age: int | None = None
