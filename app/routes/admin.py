from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

from app.config.database import get_db
from app.security.jwt import decode_access_token

from app.models.user import User
from app.models.company import Company
from app.models.task import Task

from app.schemas.company import CompanyOut
from app.schemas.task import TaskOut
from app.schemas.user import UserOut

router = APIRouter(prefix="/admin", tags=["Admin"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# ----------------------------------------
# GET CURRENT USER
# ----------------------------------------
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")

    return user

# ----------------------------------------
# ADMIN PERMISSION CHECK
# ----------------------------------------
def admin_required(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

# ----------------------------------------
# ADMIN ROUTES
# ----------------------------------------
@router.get("/users", response_model=list[UserOut])
def get_all_users(
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    """
    Admin can view all users in the system.
    """
    return db.query(User).all()

@router.get("/companies", response_model=list[CompanyOut])
def get_all_companies(
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    """
    Admin can list all companies.
    """
    return db.query(Company).all()

@router.get("/tasks", response_model=list[TaskOut])
def get_all_tasks(
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    """
    Admin can view all tasks from all employees.
    """
    return db.query(Task).all()

@router.get("/company/{company_id}/employees", response_model=list[UserOut])
def get_employees_by_company(
    company_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    """
    Admin can view all employees in a specific company.
    """
    return db.query(User).filter(User.company_id == company_id).all()

@router.get("/employee/{user_id}/tasks", response_model=list[TaskOut])
def get_tasks_of_employee(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    """
    Admin can view all tasks assigned to a specific employee.
    """
    return db.query(Task).filter(Task.user_id == user_id).all()
