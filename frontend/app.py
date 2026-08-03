import streamlit as st

from ui.register import register_page
from ui.dashboard import show_dashboard

st.set_page_config(
    page_title="LitAgentAI",
    page_icon="📚",
    layout="wide"
)

if "page" not in st.session_state:
    st.session_state.page = "register"

if st.session_state.page == "register":
    register_page()

elif st.session_state.page == "dashboard":
    show_dashboard()