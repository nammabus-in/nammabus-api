from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import buses, bookings, quotes, districts, auth, admin

app = FastAPI(
    title="NammaBus API",
    description="NammaBus — நம்ம Bus · Zero Commission",
    version="1.0.0"
)

@app.middleware("http")
async def add_cors_headers(request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(districts.router, prefix="/api/districts", tags=["Districts"])
app.include_router(buses.router,     prefix="/api/buses",     tags=["Buses"])
app.include_router(bookings.router,  prefix="/api/bookings",  tags=["Bookings"])
app.include_router(quotes.router,    prefix="/api/quotes",    tags=["Quotes"])
app.include_router(auth.router,      prefix="/api/auth",      tags=["Auth"])
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])

@app.get("/")
def root():
    return {"message": "NammaBus API is running", "commission": "₹0"}