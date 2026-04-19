from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()

class BookingRequest(BaseModel):
    busId: str
    customerName: str
    customerPhone: str
    customerEmail: Optional[str] = None
    journeyDate: str
    returnDate: Optional[str] = None
    passengers: int
    pickupLocation: str
    specialRequirements: Optional[str] = None
    paymentMethod: str

@router.post("/")
def create_booking(booking: BookingRequest):
    booking_id = f"NMB{datetime.now().strftime('%Y%m%d%H%M%S')}"
    return {
        "bookingId": booking_id,
        "status": "confirmed",
        "message": f"Booking #{booking_id} confirmed! Operator will contact you within 30 mins.",
    }
