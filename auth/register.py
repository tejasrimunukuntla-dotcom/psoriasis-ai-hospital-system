"""
=========================================================
Psoriasis AI Analytics V2
Register Module
=========================================================
"""
import streamlit as st
from database.models import (
    create_user,
    create_profile,
    get_user_by_username
)
from auth.password_utils import hash_password

from utils.validators import (
    is_valid_email,
    is_valid_username,
    is_valid_password,
    is_valid_age
)

def register_page():

    st.title("📝 Create New Account")
    st.markdown("---")

    full_name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )

    username = st.text_input(
        "Username",
        placeholder="Choose a unique username"
    )

    email = st.text_input(
        "Email",
        placeholder="example@gmail.com"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    age = st.text_input(
        "Age",
        placeholder="Enter your age"
    )

    register_btn = st.button(
        "Create Account",
        use_container_width=True
    )

    if not register_btn:
        return

    if not all([
        full_name,
        username,
        email,
        password,
        confirm_password,
        age
    ]):
        st.error("Please fill all required fields.")
        return

    if password != confirm_password:
        st.error("Passwords do not match.")
        return

    if not is_valid_username(username):
        st.error("Invalid username.")
        return

    if not is_valid_email(email):
        st.error("Invalid email address.")
        return

    if not is_valid_password(password):
        st.error("Password does not meet requirements.")
        return

    if not is_valid_age(age):
        st.error("Invalid age.")
        return

    # Username must be unique
    if get_user_by_username(username):
        st.error("Username already exists.")
        return

    hashed_password = hash_password(password)

    try:

        user_id = create_user(
            full_name=full_name.strip(),
            username=username.strip(),
            email=email.strip().lower(),
            password=hashed_password,
            gender=gender,
            age=int(age)
        )

        create_profile(user_id)

        st.success("✅ Registration Successful!")
        st.info("You can now login using your username.")

    except Exception as e:

        st.error("Registration failed.")

        with st.expander("Developer Details"):
            st.code(str(e))