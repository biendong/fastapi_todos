from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    first_name: str | None = None
    last_name: str | None = None
    company_id: int | None = None

class UserOut(BaseModel):
    id: int
    email: EmailStr
    username: str
    first_name: str | None = None
    last_name: str | None = None
    is_admin: bool

    class Config:
        from_attributes = True