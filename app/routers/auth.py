from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.database import get_db
from app import models
from app.auth import hash_password, verify_password, create_access_token

router = APIRouter()

class RegisterRequest(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    password: str
    business_name: str
    district: str
    whatsapp: str
    since_year: Optional[int] = None

class LoginRequest(BaseModel):
    phone: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    role: str
    name: str
    is_approved: bool

@router.post("/register")
def register_operator(req: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.phone == req.phone).first()
    if existing:
        raise HTTPException(status_code=400, detail="Phone number already registered")

    user = models.User(
        name=req.name,
        phone=req.phone,
        email=req.email,
        password_hash=hash_password(req.password),
        role="operator",
        is_approved=False,
        is_active=True
    )
    db.add(user)
    db.flush()

    operator = models.Operator(
        user_id=user.id,
        business_name=req.business_name,
        district=req.district,
        phone=req.phone,
        whatsapp=req.whatsapp,
        since_year=req.since_year,
        is_verified=False
    )
    db.add(operator)
    db.commit()
    db.refresh(user)

    return {
        "message": "Registration successful! Wait for admin approval.",
        "user_id": user.id
    }

@router.post("/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.phone == req.phone).first()

    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Wrong phone number or password"
        )

    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is deactivated")

    token = create_access_token({"sub": user.phone, "role": user.role})

    return TokenResponse(
        access_token=token,
        token_type="bearer",
        role=user.role,
        name=user.name,
        is_approved=user.is_approved
    )