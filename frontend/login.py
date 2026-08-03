import re

import streamlit as st

from api_client import login

st.set_page_config(page_title="Login", page_icon="🔒", layout="centered")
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

# ---------- CSS: dark glassmorphism to match the reference design ----------
st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top, #1a2236 0%, #0b0e1a 70%);
    }
    #MainMenu, footer, header { visibility: hidden; }

    .login-icon {
        text-align: center;
        font-size: 48px;
        margin-bottom: 4px;
    }
    .login-title {
        text-align: center;
        color: #f5f5f7;
        font-size: 28px;
        font-weight: 700;
        margin-bottom: 4px;
    }
    .login-subtitle {
        text-align: center;
        color: #8b93a7;
        font-size: 14px;
        margin-bottom: 28px;
    }

    .glass-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        backdrop-filter: blur(12px);
        padding: 28px 28px 20px 28px;
        max-width: 420px;
        margin: 0 auto;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
    }

    .tab-row {
        display: flex;
        gap: 24px;
        border-bottom: 1px solid rgba(255,255,255,0.08);
        margin-bottom: 22px;
    }
    .tab-active {
        color: #f5f5f7;
        font-weight: 600;
        padding-bottom: 10px;
        border-bottom: 2px solid #e2483d;
    }
    .tab-inactive {
        color: #5c6377;
        padding-bottom: 10px;
        cursor: not-allowed;
    }

    div[data-testid="stTextInput"] input {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #f5f5f7 !important;
        border-radius: 8px !important;
    }
    div[data-testid="stTextInput"] label {
        color: #b8bfd1 !important;
        font-size: 13px !important;
    }

    div[data-testid="stFormSubmitButton"],
    div[data-testid="stFormSubmitButton"] > div {
        width: 100% !important;
    }
    div[data-testid="stFormSubmitButton"] button,
    button[kind="formSubmit"],
    button[kind="primary"] {
        background: #e2483d !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        width: 100% !important;
        min-height: 46px !important;
        padding: 10px 24px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        margin-top: 6px !important;
        box-sizing: border-box !important;
    }
    div[data-testid="stFormSubmitButton"] button:hover,
    button[kind="formSubmit"]:hover,
    button[kind="primary"]:hover {
        background: #c93b31 !important;
    }

    .forgot-link {
        text-align: right;
        margin-top: 6px;
    }
    .forgot-link button {
        background: none !important;
        border: none !important;
        color: #8b93a7 !important;
        font-size: 13px !important;
        padding: 0 !important;
    }
    .forgot-link button:hover {
        color: #e2483d !important;
    }

    @media (max-width: 480px) {
        .glass-card { padding: 20px 16px; margin: 0 12px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Client-side validation helpers (mirrors backend rules) ----------
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
SPECIAL_CHARS = r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>/?\\|`~]"


def validate_email_format(email: str) -> str | None:
    if not email:
        return "Email is required."
    if not EMAIL_REGEX.match(email):
        return "Please enter a valid email address."
    return None


def validate_password_rules(password: str) -> str | None:
    if not password:
        return "Password is required."
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least 1 uppercase letter."
    if not re.search(SPECIAL_CHARS, password):
        return "Password must contain at least 1 special character."
    if sum(c.isdigit() for c in password) > 3:
        return "Password must not contain more than 3 digits."
    return None


# ---------- UI ----------
# st.markdown('<div class="login-icon">🔒</div>', unsafe_allow_html=True)
st.markdown('<div class="login-title">Welcome</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="login-subtitle">Sign in to your account</div>',
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown(
    """
    <div class="tab-row">
        <div class="tab-active">Log In</div>
        <div class="tab-inactive" title="Not available in this module">Create Account</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if "auth_token" not in st.session_state:
    st.session_state.auth_token = None

with st.form("login_form", clear_on_submit=False):
    email = st.text_input("Email", placeholder="you@example.com")
    password = st.text_input("Password", type="password", placeholder="••••••••")
    submitted = st.form_submit_button("Log In")

    if submitted:
        email_error = validate_email_format(email)
        password_error = validate_password_rules(password)

        if email_error:
            st.error(email_error)
        elif password_error:
            st.error(password_error)
        else:
            success, result = login(email, password)
            if success:
                st.session_state.auth_token = result["access_token"]
                st.success("Login successful!")
            else:
                st.error(result)

st.markdown('<div class="forgot-link">', unsafe_allow_html=True)

if st.button("Forgot Password?", key="forgot_pw"):
    st.switch_page("pages/forgot_password.py")

st.markdown("</div>", unsafe_allow_html=True)

#  if st.session_state.auth_token:
#      with st.expander("Debug: view token"):
#         st.code(st.session_state.auth_token)