from fastapi import APIRouter
from .models import TaskRequest, UserRequest

router = APIRouter()

@router.post("/task/create")
def create_task(request: TaskRequest):
    return {"status": "Task created", "task": request}

@router.post("/user/register")
def register_user(request: UserRequest):
    return {"status": "User registered", "user": request}
