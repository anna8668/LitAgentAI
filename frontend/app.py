import streamlit as st

from ui.login import login_page
from ui.dashboard import show_dashboard

st.set_page_config(
    page_title="LitAgentAI",
    page_icon="📚",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    show_dashboard()
else:
    login_page()