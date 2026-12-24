import streamlit as st

def render():
    user = st.session_state.user
    st.markdown("<h1 class='page-title'>Your profile</h1><p class='muted'>Manage your account information.</p>", unsafe_allow_html=True)
    with st.form("profile_form"):
        name = st.text_input("Full name", value=user["full_name"])
        email = st.text_input("Email address", value=user["email"], disabled=True)
        phone = st.text_input("Phone number", value=user.get("phone", ""))
        submitted = st.form_submit_button("Save changes")
    if submitted:
        if not name.strip():
            st.error("Name cannot be empty.")
        else:
            try:
                st.session_state.db.update_user(user["id"], name.strip(), phone.strip())
                st.session_state.user["full_name"] = name.strip()
                st.session_state.user["phone"] = phone.strip()
                st.success("Profile updated.")
                st.rerun()
            except Exception as exc:
                st.error(f"Could not update profile: {exc}")
