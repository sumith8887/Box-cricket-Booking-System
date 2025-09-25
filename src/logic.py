# logic.py
from db_manager import (
    create_user, get_user_by_id, get_all_users, update_user, delete_user,
    create_turf, get_turf_by_id, get_all_turfs, update_turf, delete_turf,
    create_booking, get_booking_by_id, get_all_bookings, update_booking, delete_booking,
    create_payment, get_payment_by_id, get_all_payments, update_payment, delete_payment,
    create_admin, get_admin_by_id, get_all_admins, update_admin, delete_admin
)

# ---------------- Users Logic ----------------
class UserLogic:
    @staticmethod
    def register_user(name, email, phone, password_hash):
        """Registers a new user (checks duplicate email/phone)."""
        existing = [u for u in get_all_users().data if u["email"] == email or u["phone"] == phone]
        if existing:
            return {"error": "User with this email/phone already exists"}
        return create_user(name, email, phone, password_hash)

    @staticmethod
    def login_user(email, password_hash):
        """Simple login check."""
        users = get_all_users().data
        for u in users:
            if u["email"] == email and u["password_hash"] == password_hash:
                return {"success": True, "user": u}
        return {"error": "Invalid credentials"}


# ---------------- Turfs Logic ----------------
class TurfLogic:
    @staticmethod
    def add_turf(turf_name, location, price_per_hour, description=None):
        return create_turf(turf_name, location, price_per_hour, description)

    @staticmethod
    def search_turfs(location=None):
        turfs = get_all_turfs().data
        if location:
            return [t for t in turfs if location.lower() in t["location"].lower()]
        return turfs


# ---------------- Bookings Logic ----------------
class BookingLogic:
    @staticmethod
    def book_turf(user_id, turf_id, booking_date, start_time, end_time):
        """Checks turf availability before booking."""
        bookings = [b for b in get_all_bookings().data
                    if b["turf_id"] == turf_id and b["booking_date"] == booking_date]

        for b in bookings:
            if not (end_time <= b["start_time"] or start_time >= b["end_time"]):
                return {"error": "Time slot not available"}

        return create_booking(user_id, turf_id, booking_date, start_time, end_time)

    @staticmethod
    def cancel_booking(booking_id):
        """Cancels a booking by updating status."""
        booking = get_booking_by_id(booking_id).data
        if not booking:
            return {"error": "Booking not found"}
        return update_booking(booking_id, {"status": "Cancelled"})


# ---------------- Payments Logic ----------------
class PaymentLogic:
    @staticmethod
    def make_payment(booking_id, amount, method):
        """Handles payment after booking."""
        booking = get_booking_by_id(booking_id).data
        if not booking:
            return {"error": "Invalid booking"}
        return create_payment(booking_id, amount, method, status="Completed")


# ---------------- Admins Logic ----------------
class AdminLogic:
    @staticmethod
    def admin_login(email, password_hash):
        """Simple admin login."""
        admins = get_all_admins().data
        for a in admins:
            if a["email"] == email and a["password_hash"] == password_hash:
                return {"success": True, "admin": a}
        return {"error": "Invalid admin credentials"}

    @staticmethod
    def view_all_bookings():
        """Admin can view all bookings with user + turf details."""
        bookings = get_all_bookings().data
        users = {u["user_id"]: u for u in get_all_users().data}
        turfs = {t["turf_id"]: t for t in get_all_turfs().data}

        enriched = []
        for b in bookings:
            enriched.append({
                "booking_id": b["booking_id"],
                "user": users.get(b["user_id"]),
                "turf": turfs.get(b["turf_id"]),
                "date": b["booking_date"],
                "start_time": b["start_time"],
                "end_time": b["end_time"],
                "status": b["status"]
            })
        return enriched
