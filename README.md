# NammaBus — Backend (Python FastAPI)

## How to run locally

### Step 1: Install Python
Download from: https://python.org (version 3.11+)

### Step 2: Open terminal in this folder
```bash
cd guberan-api
```

### Step 3: Install packages
```bash
pip install -r requirements.txt
```

### Step 4: Start the server
```bash
uvicorn app.main:app --reload --port 8000
```

### Step 5: Open API documentation
Browser: http://localhost:8000/docs
(FastAPI auto-generates this — you can test every API here!)

## API Endpoints
| Method | URL                          | What it does                  |
|--------|------------------------------|-------------------------------|
| GET    | /api/districts               | Get all Tamil Nadu districts  |
| GET    | /api/buses/search?district=  | Search buses (local + nearby) |
| GET    | /api/buses/{id}              | Get one bus with media        |
| POST   | /api/bookings                | Create a booking              |
| POST   | /api/quotes                  | Submit a quote request        |
