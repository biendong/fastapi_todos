from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

from app.config.database import get_db
from app.security.jwt import decode_access_token
from app.models.user import User
from app.models.task import Task
from app.schemas.task import TaskOut

router = APIRouter(prefix="/employee", tags=["Employee"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# ---------------------------
#   AUTH HELPERS
# ---------------------------
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    """Extract current authenticated user."""
    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    return user

# ---------------------------
#   EMPLOYEE ROUTES
# ---------------------------
@router.get("/me", response_model=dict)
def my_profile(current_user: User = Depends(get_current_user)):
    """Return basic profile details."""
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "company_id": current_user.company_id,
    }

@router.get("/me/tasks", response_model=list[TaskOut])
def my_tasks(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Employee can view only their own tasks."""
    return db.query(Task).filter(Task.user_id == current_user.id).all()

@router.patch("/me/tasks/{task_id}", response_model=TaskOut)
def update_my_task(
    task_id: int,
    status: str | None = None,
    priority: int | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Employee can update ONLY their own task (status/priority)."""

    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()

    if not task:
        raise HTTPException(404, "Task not found or not assigned to you")

    if status is not None:
        task.status = status
    if priority is not None:
        task.priority = priority

    db.commit()
    db.refresh(task)
    return task
