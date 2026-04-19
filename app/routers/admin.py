from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models

router = APIRouter()

@router.get("/operators")
def get_all_operators(db: Session = Depends(get_db)):
    operators = db.query(models.Operator).all()
    result = []
    for op in operators:
        user = db.query(models.User).filter(models.User.id == op.user_id).first()
        result.append({
            "id": op.id,
            "user_id": op.user_id,
            "business_name": op.business_name,
            "district": op.district,
            "phone": op.phone,
            "whatsapp": op.whatsapp,
            "rating": float(op.rating),
            "is_verified": op.is_verified,
            "since_year": op.since_year,
            "is_approved": user.is_approved if user else False,
        })
    return result

@router.get("/buses")
def get_all_buses(db: Session = Depends(get_db)):
    buses = db.query(models.Bus).all()
    result = []
    for bus in buses:
        result.append({
            "id": bus.id,
            "name": bus.name,
            "bus_type": bus.bus_type,
            "seats": bus.seats,
            "district": bus.district,
            "price_per_day": float(bus.price_per_day),
            "is_available": bus.is_available,
            "rating": float(bus.rating),
        })
    return result

@router.post("/approve-operator/{user_id}")
def approve_operator(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_approved = True
    operator = db.query(models.Operator).filter(models.Operator.user_id == user_id).first()
    if operator:
        operator.is_verified = True
    db.commit()
    return {"message": "Operator approved successfully!"}