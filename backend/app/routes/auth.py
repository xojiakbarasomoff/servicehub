from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas, config
import random
import jwt
from datetime import datetime, timedelta

router = APIRouter(prefix="/auth", tags=["auth"])

def generate_otp() -> str:
    return f"{random.randint(100000, 999999)}"

def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, config.SECRET_KEY, algorithm="HS256")
    return encoded_jwt

@router.post("/request-otp", response_model=dict)
def request_otp(body: schemas.RequestOTP, db: Session = Depends(get_db)):
    phone = body.phone.strip()
    user = crud.get_user_by_phone(db, phone)
    if not user:
        user = crud.create_user(db, phone)
    otp = generate_otp()
    crud.set_otp(db, user, otp)
    # Test mode: print OTP to container logs / console (later replace with SMS provider)
    print(f"[TEST OTP] phone={phone} otp={otp}")
    return {"detail": "OTP sent (test mode). Check backend console/logs."}

@router.post("/verify-otp", response_model=schemas.Token)
def verify_otp(body: schemas.VerifyOTP, db: Session = Depends(get_db)):
    phone = body.phone.strip()
    user = crud.get_user_by_phone(db, phone)
    if not user or not user.otp_code:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="OTP not requested")
    if user.otp_code != body.otp:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid OTP")
    crud.verify_otp(db, user)
    token = create_access_token({"sub": str(user.id), "role": user.role})
    return {"access_token": token, "token_type": "bearer"}
