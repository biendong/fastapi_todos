import logging
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.services.user_service import get_user_by_username, create_user
from app.schemas.auth import Token
from app.security.jwt import create_access_token
from app.utils.password import verify_password

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post('/login', response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = get_user_by_username(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')

    access_token = create_access_token(subject=user.id)
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.post('/register', response_model=dict)
def register(payload: dict, db: Session = Depends(get_db)):
    # a minimal register endpoint (expand validation in real app)
    user = create_user(db, **payload)
    return {"id": user.id, "username": user.username}
