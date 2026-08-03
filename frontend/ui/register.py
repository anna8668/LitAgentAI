import streamlit as st
from ui.components import header


def register_page():

    header(
        "📝 Create Account",
        "Create your LitAgentAI account."
    )

    with st.form("register_form"):

        email = st.text_input(
            "Email",
            placeholder="Enter your email"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Create a password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            placeholder="Re-enter password"
        )

        submitted = st.form_submit_button(
            "Register",
            use_container_width=True
        )

    if submitted:

        if not email or not password or not confirm_password:
            st.error("Please fill all fields.")
            return

        if password != confirm_password:
            st.error("Passwords do not match.")
            return

        # Backend API call yahan aayegi

        st.session_state.page = "dashboard"
        st.rerun()