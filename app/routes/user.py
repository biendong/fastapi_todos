from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.user import User
from app.schemas.user import UserOut, UserCreate
from app.services.user_service import create_user, get_user, get_user_by_username
from app.security.jwt import decode_access_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/users", tags=["Users"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(401, "Invalid or expired token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")

    return user

def admin_required(current: User = Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403, "Admins only")
    return current

@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), admin: User = Depends(admin_required)):
    return db.query(User).all()

@router.get("/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(admin_required)):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return user

@router.post("/", response_model=UserOut)
def create_new_user(payload: UserCreate, db: Session = Depends(get_db), admin: User = Depends(admin_required)):
    exists = get_user_by_username(db, payload.username)
    if exists:
        raise HTTPException(400, "Username already taken")

    user = create_user(
        db,
        email=payload.email,
        username=payload.username,
        password=payload.password,
        first_name=payload.first_name,
        last_name=payload.last_name,
        company_id=payload.company_id,
    )
    return user

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(admin_required)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")

    db.delete(user)
    db.commit()
    return {"deleted": user_id}
