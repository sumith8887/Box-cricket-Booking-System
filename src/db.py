# db_manager.py
import os
from supabase import create_client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Create a Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ---------------- Users ----------------
def create_user(name, email, phone, password_hash):
    return supabase.table("users").insert({
        "name": name,
        "email": email,
        "phone": phone,
        "password_hash": password_hash
    }).execute()

def get_all_users():
    return supabase.table("users").select("*").execute()

def get_user_by_id(user_id):
    return supabase.table("users").select("*").eq("user_id", user_id).execute()

def update_user(user_id, updates: dict):
    return supabase.table("users").update(updates).eq("user_id", user_id).execute()

def delete_user(user_id):
    return supabase.table("users").delete().eq("user_id", user_id).execute()


# ---------------- Turfs ----------------
def create_turf(turf_name, location, price_per_hour, description=None):
    return supabase.table("turfs").insert({
        "turf_name": turf_name,
        "location": location,
        "price_per_hour": price_per_hour,
        "description": description,
        "is_active": True
    }).execute()

def get_all_turfs():
    return supabase.table("turfs").select("*").execute()

def get_turf_by_id(turf_id):
    return supabase.table("turfs").select("*").eq("turf_id", turf_id).execute()

def update_turf(turf_id, updates: dict):
    return supabase.table("turfs").update(updates).eq("turf_id", turf_id).execute()

def delete_turf(turf_id):
    return supabase.table("turfs").delete().eq("turf_id", turf_id).execute()


# ---------------- Bookings ----------------
def create_booking(user_id, turf_id, booking_date, start_time, end_time):
    return supabase.table("bookings").insert({
        "user_id": user_id,
        "turf_id": turf_id,
        "booking_date": booking_date,
        "start_time": start_time,
        "end_time": end_time,
        "status": "Pending"
    }).execute()

def get_all_bookings():
    return supabase.table("bookings").select("*").execute()

def get_booking_by_id(booking_id):
    return supabase.table("bookings").select("*").eq("booking_id", booking_id).execute()

def update_booking(booking_id, updates: dict):
    return supabase.table("bookings").update(updates).eq("booking_id", booking_id).execute()

def delete_booking(booking_id):
    return supabase.table("bookings").delete().eq("booking_id", booking_id).execute()


# ---------------- Payments ----------------
def create_payment(booking_id, amount, method, status="Completed"):
    return supabase.table("payments").insert({
        "booking_id": booking_id,
        "amount": amount,
        "payment_method": method,
        "payment_status": status
    }).execute()

def get_all_payments():
    return supabase.table("payments").select("*").execute()

def get_payment_by_id(payment_id):
    return supabase.table("payments").select("*").eq("payment_id", payment_id).execute()

def update_payment(payment_id, updates: dict):
    return supabase.table("payments").update(updates).eq("payment_id", payment_id).execute()

def delete_payment(payment_id):
    return supabase.table("payments").delete().eq("payment_id", payment_id).execute()


# ---------------- Admins ----------------
def create_admin(name, email, phone, password_hash):
    return supabase.table("admins").insert({
        "name": name,
        "email": email,
        "phone": phone,
        "password_hash": password_hash
    }).execute()

def get_all_admins():
    return supabase.table("admins").select("*").execute()

def get_admin_by_id(admin_id):
    return supabase.table("admins").select("*").eq("admin_id", admin_id).execute()

def update_admin(admin_id, updates: dict):
    return supabase.table("admins").update(updates).eq("admin_id", admin_id).execute()

def delete_admin(admin_id):
    return supabase.table("admins").delete().eq("admin_id", admin_id).execute()
