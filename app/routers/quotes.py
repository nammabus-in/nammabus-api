from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()

class QuoteRequest(BaseModel):
    customerName: str
    customerPhone: str
    fromDistrict: str
    destination: str
    journeyDate: str
    returnDate: Optional[str] = None
    passengers: int
    busType: Optional[str] = None
    purpose: Optional[str] = None
    notes: Optional[str] = None

@router.post("/")
def submit_quote(quote: QuoteRequest):
    quote_id = f"NMQ{datetime.now().strftime('%Y%m%d%H%M%S')}"
    return {
        "quoteId": quote_id,
        "status": "received",
        "message": f"Quote #{quote_id} received! We'll call {quote.customerPhone} within 30 minutes.",
    }
