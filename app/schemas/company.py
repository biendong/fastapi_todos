from pydantic import BaseModel

class CompanyCreate(BaseModel):
    name: str
    description: str | None
    mode: str | None
    rating: int | None

class CompanyOut(BaseModel):
    id: int
    name: str
    description: str | None
    mode: str | None
    rating: int | None

    class Config:
        from_attributes = True
