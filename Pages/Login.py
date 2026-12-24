import streamlit as st
from Models.User import User

def render():
    st.markdown("<div class='auth-wrap'>", unsafe_allow_html=True)
    st.markdown("<div class='eyebrow'>WELCOME BACK</div><h1 class='page-title'>Login to your account</h1><p class='muted'>Your next favourite find is just a few clicks away.</p>", unsafe_allow_html=True)
    with st.form("login_form"):
        email = st.text_input("Email address", placeholder="you@example.com")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submitted = st.form_submit_button("Login", use_container_width=True)
    if submitted:
        if not email.strip() or not password:
            st.error("Please enter your email and password.")
        else:
            try:
                user = st.session_state.db.get_user_by_email(email)
                if user and User.verify_password(password, user["password_hash"]):
                    st.session_state.user = {
                        "id": user["id"], "full_name": user["full_name"],
                        "email": user["email"], "phone": user.get("phone") or ""
                    }
                    st.session_state.page = "Home"
                    st.rerun()
                else:
                    st.error("Invalid email or password.")
            except Exception as exc:
                st.error(f"Login failed: {exc}")
    st.markdown("<div class='auth-switch'>New to ShopEase?</div>", unsafe_allow_html=True)
    if st.button("Create an account", use_container_width=True):
        st.session_state.page = "Signup"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
