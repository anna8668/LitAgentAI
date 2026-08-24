import streamlit as st

from ui.register import register_page
from ui.login import login_page
from ui.dashboard import show_dashboard


st.set_page_config(
    page_title="LitAgentAI",
    page_icon="📚",
    layout="wide"
)


# -------------------------
# SESSION STATE
# -------------------------

if "page" not in st.session_state:
    st.session_state.page = "register"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# -------------------------
# ROUTING
# -------------------------

if st.session_state.logged_in:
    show_dashboard()

elif st.session_state.page == "register":
    register_page()

elif st.session_state.page == "login":
    login_page()

else:
    st.session_state.page = "login"
    st.rerun()