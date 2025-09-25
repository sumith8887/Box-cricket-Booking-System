# frontend/app.py
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# ------------------------
# Session State for Login
# ------------------------
if "user" not in st.session_state:
    st.session_state.user = None

# ------------------------
# Sidebar Navigation
# ------------------------
st.sidebar.title("Box-Cricket Booking System")
menu = st.sidebar.radio("Menu", ["Home", "Register", "Login", "Turfs", "Logout"])

# ------------------------
# Home Page
# ------------------------
if menu == "Home":
    st.title("Welcome to Box-Cricket Booking System")
    st.write("Book your turf easily and securely!")

# ------------------------
# User Registration
# ------------------------
elif menu == "Register":
    st.title("Register")
    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "password_hash": password
        }
        res = requests.post(f"{API_URL}/users/register", json=data).json()
        if "error" in res:
            st.error(res["error"])
        else:
            st.success("Registration successful! Please login.")

# ------------------------
# User Login
# ------------------------
elif menu == "Login":
    st.title("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        data = {"email": email, "password_hash": password}
        res = requests.post(f"{API_URL}/users/login", json=data).json()
        if "error" in res:
            st.error(res["error"])
        else:
            st.session_state.user = res["user"]
            st.success(f"Welcome {res['user']['name']}!")

# ------------------------
# List Turfs & Booking
# ------------------------
elif menu == "Turfs":
    if st.session_state.user is None:
        st.warning("Please login first.")
    else:
        st.title("Available Turfs")
        location_filter = st.text_input("Filter by location")
        params = {"location": location_filter} if location_filter else {}
        turfs = requests.get(f"{API_URL}/turfs", params=params).json()

        for turf in turfs:
            st.subheader(turf["turf_name"])
            st.write(f"Location: {turf['location']}")
            st.write(f"Price per hour: ₹{turf['price_per_hour']}")
            st.write(f"Description: {turf.get('description', '-')}")
            
            with st.expander("Book this turf"):
                booking_date = st.date_input("Booking Date")
                start_time = st.time_input("Start Time")
                end_time = st.time_input("End Time")
                if st.button(f"Book {turf['turf_name']}", key=turf["turf_id"]):
                    data = {
                        "user_id": st.session_state.user["user_id"],
                        "turf_id": turf["turf_id"],
                        "booking_date": str(booking_date),
                        "start_time": start_time.strftime("%H:%M:%S"),
                        "end_time": end_time.strftime("%H:%M:%S")
                    }
                    res = requests.post(f"{API_URL}/bookings", json=data).json()
                    if "error" in res:
                        st.error(res["error"])
                    else:
                        st.success("Booking successful!")

# ------------------------
# Logout
# ------------------------
elif menu == "Logout":
    st.session_state.user = None
    st.success("Logged out successfully!")