import streamlit as st


def load_css():
    try:
        with open("CSS/style.css", "r", encoding="utf-8") as file:
            st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("CSS/style.css was not found.")

load_css()

def render():
    st.markdown("<div class='auth-wrap'>", unsafe_allow_html=True)
    st.markdown("<div class='eyebrow'>JOIN SHOEASE</div><h1 class='page-title'>Create your account</h1><p class='muted'>Sign up to save your cart and track your orders.</p>", unsafe_allow_html=True)
    with st.form("signup_form"):
        full_name = st.text_input("Full name", placeholder="Your name")
        email = st.text_input("Email address", placeholder="you@example.com")
        phone = st.text_input("Phone number (optional)")
        password = st.text_input("Password", type="password", help="Use at least 8 characters.")
        confirm = st.text_input("Confirm password", type="password")
        submitted = st.form_submit_button("Create account", use_container_width=True)
    if submitted:
        if not full_name.strip() or not email.strip() or not password:
            st.error("Name, email and password are required.")
        elif "@" not in email or "." not in email.split("@")[-1]:
            st.error("Enter a valid email address.")
        elif len(password) < 8:
            st.error("Password must contain at least 8 characters.")
        elif password != confirm:
            st.error("Passwords do not match.")
        else:
            try:
                st.session_state.db.create_user(
                    full_name.strip(), email, User.hash_password(password), phone.strip()
                )
                st.success("Account created! You can now log in.")
                st.session_state.page = "Login"
            except Exception as exc:
                if "Duplicate" in str(exc):
                    st.error("An account with this email already exists.")
                else:
                    st.error(f"Could not create account: {exc}")
    if st.button("← Back to login", use_container_width=True):
        st.session_state.page = "Login"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
