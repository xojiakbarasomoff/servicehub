from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

class RequestOTP(BaseModel):
    phone: str

class VerifyOTP(BaseModel):
    phone: str
    otp: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: UUID
    phone: str
    name: Optional[str] = None
    role: str
    is_verified: bool

    class Config:
        orm_mode = True
