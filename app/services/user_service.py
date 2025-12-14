from sqlalchemy.orm import Session
from app.models.user import User
from app.utils.password import hash_password

def create_user(db: Session, *, email: str, username: str, password: str, first_name=None, last_name=None, company_id=None, is_admin=False):
    user = User(
    email=email,
    username=username,
    first_name=first_name,
    last_name=last_name,
    hashed_password=hash_password(password),
    company_id=company_id,
    is_admin=is_admin,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()
