from sqlalchemy.orm import Session
from . import models
from uuid import UUID

def get_user_by_phone(db: Session, phone: str):
    return db.query(models.User).filter(models.User.phone == phone).first()

def create_user(db: Session, phone: str, role: str = "customer"):
    user = models.User(phone=phone, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def set_otp(db: Session, user: models.User, otp: str):
    user.otp_code = otp
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_otp(db: Session, user: models.User):
    user.is_verified = True
    user.otp_code = None
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_id(db: Session, user_id: UUID):
    return db.query(models.User).filter(models.User.id == user_id).first()
