import streamlit as st

st.set_page_config(
    page_title="ShopEase | Online Shopping",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <div class="brand-bar">
      <div class="brand-name">🛍️ ShopEase</div>
      <div class="brand-tagline">Everything you love, in one place.</div>
    </div>
    """, unsafe_allow_html=True)

signup = st.Page("Pages/Signup.py")
login = st.Page("Pages/Login.py")

page = st.navigation([signup,login])
page.run()