import streamlit as st


def set_auth(token: str, user_id: int, name: str, email: str):
    st.session_state.access_token = token
    st.session_state.user_id = user_id
    st.session_state.user_name = name
    st.session_state.user_email = email


def is_authenticated() -> bool:
    return bool(st.session_state.get("access_token"))


def logout():
    for key in ["access_token", "user_id", "user_name", "user_email"]:
        st.session_state.pop(key, None)
    st.session_state.page = "register"