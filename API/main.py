#frontend -----> API -----> logic -----> database ----->Response
#API/main.py

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys, os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import logic classes
from src.logic import UserLogic, TurfLogic, BookingLogic, PaymentLogic, AdminLogic

# ----- APP Setup -----
app = FastAPI(title="Box-Cricket Booking System API", version="1.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # replace with frontend domains in production
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

# ----- Logic Instances -----
user_logic = UserLogic()
turf_logic = TurfLogic()
booking_logic = BookingLogic()
payment_logic = PaymentLogic()
admin_logic = AdminLogic()

# ----- Data Models -----
# Users
class UserCreate(BaseModel):
    name: str
    email: str
    phone: str
    password_hash: str

class UserLogin(BaseModel):
    email: str
    password_hash: str


# Turfs
class TurfCreate(BaseModel):
    turf_name: str
    location: str
    price_per_hour: float
    description: str = None


# Bookings
class BookingCreate(BaseModel):
    user_id: int
    turf_id: int
    booking_date: str   # YYYY-MM-DD
    start_time: str     # HH:MM:SS
    end_time: str       # HH:MM:SS


# Payments
class PaymentCreate(BaseModel):
    booking_id: int
    amount: float
    method: str


# Admins
class AdminLogin(BaseModel):
    email: str
    password_hash: str


# ------------------------
# USERS
# ------------------------
@app.post("/users/register")
def register_user(user: UserCreate):
    res = user_logic.register_user(user.name, user.email, user.phone, user.password_hash)
    if "error" in res:
        raise HTTPException(status_code=400, detail=res["error"])
    return res

@app.post("/users/login")
def login_user(user: UserLogin):
    res = user_logic.login_user(user.email, user.password_hash)
    if "error" in res:
        raise HTTPException(status_code=401, detail=res["error"])
    return res


# ------------------------
# TURFS
# ------------------------
@app.post("/turfs")
def add_turf(turf: TurfCreate):
    return turf_logic.add_turf(turf.turf_name, turf.location, turf.price_per_hour, turf.description)

@app.get("/turfs")
def search_turfs(location: str = None):
    return turf_logic.search_turfs(location)


# ------------------------
# BOOKINGS
# ------------------------
@app.post("/bookings")
def book_turf(booking: BookingCreate):
    res = booking_logic.book_turf(
        booking.user_id, booking.turf_id,
        booking.booking_date, booking.start_time, booking.end_time
    )
    if "error" in res:
        raise HTTPException(status_code=400, detail=res["error"])
    return res

@app.put("/bookings/{booking_id}/cancel")
def cancel_booking(booking_id: int):
    res = booking_logic.cancel_booking(booking_id)
    if "error" in res:
        raise HTTPException(status_code=404, detail=res["error"])
    return res


# ------------------------
# PAYMENTS
# ------------------------
@app.post("/payments")
def make_payment(payment: PaymentCreate):
    res = payment_logic.make_payment(payment.booking_id, payment.amount, payment.method)
    if "error" in res:
        raise HTTPException(status_code=400, detail=res["error"])
    return res


# ------------------------
# ADMINS
# ------------------------
@app.post("/admins/login")
def admin_login(admin: AdminLogin):
    res = admin_logic.admin_login(admin.email, admin.password_hash)
    if "error" in res:
        raise HTTPException(status_code=401, detail=res["error"])
    return res

@app.get("/admins/bookings")
def view_all_bookings():
    return admin_logic.view_all_bookings()


# ------------------------
# RUN APP
# ------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
