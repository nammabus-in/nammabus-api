from sqlalchemy import Column, Integer, String, Boolean, Date, Text, ARRAY, TIMESTAMP, ForeignKey
from sqlalchemy import Numeric as Decimal
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    phone = Column(String(15), unique=True)
    email = Column(String(100))
    password_hash = Column(String(255))
    role = Column(String(20), default='operator')
    is_approved = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Operator(Base):
    __tablename__ = "operators"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    business_name = Column(String(150))
    district = Column(String(100))
    phone = Column(String(15))
    whatsapp = Column(String(15))
    rating = Column(Decimal(2,1), default=0.0)
    total_bookings = Column(Integer, default=0)
    since_year = Column(Integer)
    is_verified = Column(Boolean, default=False)

class Bus(Base):
    __tablename__ = "buses"
    id = Column(Integer, primary_key=True)
    operator_id = Column(Integer, ForeignKey("operators.id"))
    name = Column(String(150))
    bus_type = Column(String(20))
    seats = Column(Integer)
    price_per_day = Column(Decimal(10,2))
    district = Column(String(100))
    amenities = Column(ARRAY(String))
    is_available = Column(Boolean, default=True)
    rating = Column(Decimal(2,1), default=0.0)
    total_bookings = Column(Integer, default=0)
    manufacture_year = Column(Integer)
    permit_type = Column(String(100))
    driver_included = Column(Boolean, default=True)

class BusMedia(Base):
    __tablename__ = "bus_media"
    id = Column(Integer, primary_key=True)
    bus_id = Column(Integer, ForeignKey("buses.id"))
    media_type = Column(String(10))
    label = Column(String(100))
    url = Column(Text)
    thumbnail_url = Column(Text)
    duration_seconds = Column(Integer)
    is_protected = Column(Boolean, default=True)

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    booking_ref = Column(String(20), unique=True)
    bus_id = Column(Integer, ForeignKey("buses.id"))
    operator_id = Column(Integer, ForeignKey("operators.id"))
    customer_name = Column(String(100))
    customer_phone = Column(String(15))
    customer_email = Column(String(100))
    journey_date = Column(Date)
    return_date = Column(Date)
    passengers = Column(Integer)
    pickup_location = Column(Text)
    special_requirements = Column(Text)
    payment_method = Column(String(20))
    status = Column(String(20), default='pending')
    total_amount = Column(Decimal(10,2))
    created_at = Column(TIMESTAMP, server_default=func.now())