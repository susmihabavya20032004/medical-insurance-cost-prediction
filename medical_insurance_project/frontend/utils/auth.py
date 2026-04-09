import streamlit as st
import json
import os

USER_FILE = "users.json"

# Fixed admin
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# Load users from file
def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}


# Save users
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)


def login_user():

    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    users = load_users()

    if st.button("Login"):

        # ADMIN LOGIN (fixed)
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            st.session_state.logged_in = True
            st.session_state.role = "admin"
            st.session_state.username = "admin"

            st.success("Admin login successful")
            st.rerun()

        # EXISTING USER LOGIN
        elif username in users and users[username]["password"] == password:

            st.session_state.logged_in = True
            st.session_state.role = "user"
            st.session_state.username = username

            st.success("Login successful")
            st.rerun()

        # NEW USER AUTO REGISTER
        else:

            users[username] = {
                "password": password,
                "role": "user"
            }

            save_users(users)

            st.session_state.logged_in = True
            st.session_state.role = "user"
            st.session_state.username = username

            st.success("New user registered and logged in")
            st.rerun()