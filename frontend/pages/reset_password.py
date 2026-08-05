import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Reset Password",
    layout="centered"
)

st.markdown("""
<style>

/* Hide Streamlit UI */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

[data-testid="stSidebar"]{
    display:none;
}
[data-testid="collapsedControl"]{
    display:none;
}

/* Background */
.stApp{
    background:
    radial-gradient(circle at top,
    #1a2236 0%,
    #0b0e1a 70%);
}

/* Headings */
h1,h2,h3{
    color:white !important;
}

/* Labels */
label{
    color:#cfd5e6 !important;
}

/* Inputs */
.stTextInput input{
    background:#23293b !important;
    color:white !important;
    border:none !important;
    border-radius:10px !important;
}

/* Buttons */
.stButton>button{
    background:#e2483d !important;
    color:white !important;
    border:none !important;
    border-radius:10px !important;
    height:45px;
    font-weight:600;
}

.stButton>button:hover{
    background:#c93b31 !important;
}

/* Success message */
.stSuccess{
    border-radius:10px;
}

/* Error message */
.stError{
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)
# Hide sidebar
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
[data-testid="collapsedControl"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# Session state
if "password_reset_done" not in st.session_state:
    st.session_state.password_reset_done = False

st.title("Reset Password")

# Read token from URL
query_params = st.query_params
token = query_params.get("token", "")

if not token:
    st.error("Invalid or missing reset token.")
    st.stop()

st.success("Reset link verified.")

new_password = st.text_input(
    "New Password",
    type="password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password"
)

if st.button("Reset Password"):

    if not new_password:
        st.error("Please enter a new password.")

    elif new_password != confirm_password:
        st.error("Passwords do not match.")

    else:
        response = requests.post(
            f"{BASE_URL}/auth/auth/reset-password",
            json={
                "token": token,
                "new_password": new_password
            }
        )

        if response.status_code == 200:
            st.session_state.password_reset_done = True

        else:
            try:
                st.error(response.json()["detail"])
            except Exception:
                st.error("Something went wrong.")

# Show success after reset
if st.session_state.password_reset_done:

    st.success("Password reset successfully!")

    if st.button("← Back to Login"):
        st.session_state.page = "login"
        st.switch_page("app.py")        