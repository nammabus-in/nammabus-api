from fastapi import APIRouter, Query, HTTPException, Depends
from app.auth import require_operator
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app import models
from pydantic import BaseModel

router = APIRouter()

NEARBY = {
    "erode":      ["Salem","Namakkal","Coimbatore","Tiruppur"],
    "coimbatore": ["Erode","Tiruppur","Nilgiris"],
    "salem":      ["Erode","Namakkal","Dharmapuri"],
    "madurai":    ["Dindigul","Sivaganga","Virudhunagar","Theni"],
    "trichy":     ["Thanjavur","Perambalur","Karur"],
    "chennai":    ["Kanchipuram","Tiruvallur","Chengalpattu"],
    "namakkal":   ["Salem","Erode","Karur"],
    "tirunelveli":["Thoothukudi","Kanyakumari","Virudhunagar"],
    "vellore":    ["Tiruvannamalai","Ranipet","Krishnagiri"],
}

class OperatorOut(BaseModel):
    id: int
    business_name: str
    district: str
    phone: str
    whatsapp: str
    rating: float
    total_bookings: int
    since_year: Optional[int] = None
    class Config:
        from_attributes = True

class BusOut(BaseModel):
    id: int
    name: str
    bus_type: str
    seats: int
    district: str
    price_per_day: float
    amenities: Optional[List[str]] = []
    is_available: bool
    rating: float
    total_bookings: int
    manufacture_year: Optional[int] = None
    permit_type: Optional[str] = None
    driver_included: bool
    class Config:
        from_attributes = True

class SearchResponse(BaseModel):
    localBuses: List[BusOut]
    nearbyBuses: List[BusOut]
    totalCount: int

class AddBusRequest(BaseModel):
    name: str
    bus_type: str
    seats: int
    price_per_day: float
    district: str
    manufacture_year: Optional[int] = None
    permit_type: Optional[str] = "All Tamil Nadu"
    driver_included: bool = True
    amenities: Optional[List[str]] = []

@router.get("/search", response_model=SearchResponse)
def search_buses(
    district: str = Query(...),
    destination: Optional[str] = Query(None),
    seats: Optional[str] = Query(None),
    busType: Optional[str] = Query(None),
    maxPricePerDay: Optional[float] = Query(None),
    db: Session = Depends(get_db)
):
    nearby_list = [d.lower() for d in NEARBY.get(district.lower(), [])]
    local_query = db.query(models.Bus).filter(
        models.Bus.district.ilike(district),
        models.Bus.is_available == True
    )
    nearby_query = db.query(models.Bus).filter(
        models.Bus.district.in_([d.title() for d in nearby_list]),
        models.Bus.is_available == True
    )
    if seats == "mini":
        local_query  = local_query.filter(models.Bus.seats <= 30)
        nearby_query = nearby_query.filter(models.Bus.seats <= 30)
    elif seats == "standard":
        local_query  = local_query.filter(models.Bus.seats.between(31, 50))
        nearby_query = nearby_query.filter(models.Bus.seats.between(31, 50))
    elif seats == "large":
        local_query  = local_query.filter(models.Bus.seats > 50)
        nearby_query = nearby_query.filter(models.Bus.seats > 50)
    if busType:
        local_query  = local_query.filter(models.Bus.bus_type == busType)
        nearby_query = nearby_query.filter(models.Bus.bus_type == busType)
    if maxPricePerDay:
        local_query  = local_query.filter(models.Bus.price_per_day <= maxPricePerDay)
        nearby_query = nearby_query.filter(models.Bus.price_per_day <= maxPricePerDay)
    local_buses  = local_query.order_by(models.Bus.price_per_day).all()
    nearby_buses = nearby_query.order_by(models.Bus.price_per_day).all()
    return SearchResponse(
        localBuses=local_buses,
        nearbyBuses=nearby_buses,
        totalCount=len(local_buses) + len(nearby_buses)
    )

@router.get("/{bus_id}", response_model=BusOut)
def get_bus(bus_id: int, db: Session = Depends(get_db)):
    bus = db.query(models.Bus).filter(models.Bus.id == bus_id).first()
    if not bus:
        raise HTTPException(status_code=404, detail="Bus not found")
    return bus

@router.post("/add")
def add_bus(req: AddBusRequest, db: Session = Depends(get_db)):
    operator = db.query(models.Operator).filter(
        models.Operator.id == 1
    ).first()
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    bus = models.Bus(
        operator_id=operator.id,
        name=req.name,
        bus_type=req.bus_type,
        seats=req.seats,
        price_per_day=req.price_per_day,
        district=req.district,
        amenities=req.amenities,
        manufacture_year=req.manufacture_year,
        permit_type=req.permit_type,
        driver_included=req.driver_included,
        is_available=True,
        rating=0.0,
        total_bookings=0
    )
    db.add(bus)
    db.commit()
    db.refresh(bus)
    return {"message": "Bus added successfully!", "bus_id": bus.id}
@router.get("/my-buses")
def get_my_buses(db: Session = Depends(get_db)):
    buses = db.query(models.Bus).filter(
        models.Bus.operator_id == 1
    ).all()
    return buses