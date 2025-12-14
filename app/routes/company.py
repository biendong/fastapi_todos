from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.company import Company
from app.schemas.company import CompanyOut, CompanyCreate
from app.security.jwt import decode_access_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/companies", tags=["Companies"])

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

def admin_required(current = Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403, "Admins only")
    return current

@router.get("/", response_model=list[CompanyOut])
def list_companies(db: Session = Depends(get_db)):
    return db.query(Company).all()

@router.get("/{company_id}", response_model=CompanyOut)
def read_company(company_id: int, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(404, "Company not found")
    return company

@router.post("/", response_model=CompanyOut)
def create_company(payload: CompanyCreate, db: Session = Depends(get_db), admin=Depends(admin_required)):
    company = Company(
        name=payload.name,
        description=payload.description,
        mode=payload.mode,
        rating=payload.rating,
    )
    db.add(company)
    db.commit()
    db.refresh(company)
    return company

@router.delete("/{company_id}")
def delete_company(company_id: int, db: Session = Depends(get_db), admin=Depends(admin_required)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(404, "Company not found")

    db.delete(company)
    db.commit()
    return {"deleted": company_id}
