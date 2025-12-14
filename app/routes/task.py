from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskOut
from fastapi.security import OAuth2PasswordBearer
from app.security.jwt import decode_access_token

router = APIRouter(prefix="/tasks", tags=["Tasks"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(401, "Invalid token")

    from app.models.user import User
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    return user

def admin_required(current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403, "Admins only")
    return current

# -----------------
# Admin-only routes
# -----------------
@router.get("/", response_model=list[TaskOut])
def list_all_tasks(db: Session = Depends(get_db), admin=Depends(admin_required)):
    return db.query(Task).all()

@router.post("/", response_model=TaskOut)
def create_task(payload: TaskCreate, db: Session = Depends(get_db), admin=Depends(admin_required)):
    task = Task(
        summary=payload.summary,
        description=payload.description,
        status=payload.status,
        priority=payload.priority,
        user_id=payload.user_id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db), admin=Depends(admin_required)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(404, "Task not found")

    db.delete(task)
    db.commit()
    return {"deleted": task_id}

# -----------------
# Employee routes
# -----------------
@router.get("/me", response_model=list[TaskOut])
def my_tasks(current=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.user_id == current.id).all()
