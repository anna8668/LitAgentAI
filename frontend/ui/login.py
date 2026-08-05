import re
import streamlit as st

from api_client import login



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

st.markdown("""
<style>

.stApp {
    background: radial-gradient(circle at top, #1a2236 0%, #0b0e1a 70%);
}

#MainMenu,
footer,
header {
    visibility: hidden;
}

.login-title {
    text-align: center;
    color: #f5f5f7;
    font-size: 30px;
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
    background: rgba(255,255,255,0.04);
    border:1px solid rgba(255,255,255,0.08);
    border-radius:16px;
    backdrop-filter:blur(12px);
    padding:28px;
    max-width:420px;
    margin:auto;
    box-shadow:0 8px 32px rgba(0,0,0,0.35);
}

.tab-row{
    border-bottom:1px solid rgba(255,255,255,0.08);
    margin-bottom:22px;
}

.tab-active{
    color:white;
    font-weight:600;
    padding-bottom:10px;
    border-bottom:2px solid #e2483d;
    width:max-content;
}

div[data-testid="stTextInput"] input{
    background:rgba(255,255,255,0.03)!important;
    color:white!important;
    border-radius:8px!important;
    border:1px solid rgba(255,255,255,0.1)!important;
}

div[data-testid="stFormSubmitButton"] button{
    width:100%!important;
    background:#e2483d!important;
    color:white!important;
    border:none!important;
    border-radius:8px!important;
    min-height:46px!important;
    font-weight:600!important;
}

div[data-testid="stFormSubmitButton"] button:hover{
    background:#c93b31!important;
}

.forgot-link{
    text-align:right;
    margin-top:10px;
}

.forgot-link button{
    background:none!important;
    border:none!important;
    color:#8b93a7!important;
    padding:0!important;
}

.forgot-link button:hover{
    color:#e2483d!important;
}

</style>
""", unsafe_allow_html=True)

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
SPECIAL_CHARS = r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>/?\\|`~]"


def validate_email_format(email: str):
    if not email:
        return "Email is required."

    if not EMAIL_REGEX.match(email):
        return "Please enter a valid email address."

    return None


def validate_password_rules(password: str):

    if not password:
        return "Password is required."

    if len(password) < 8:
        return "Password must be at least 8 characters long."

    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter."

    if not re.search(SPECIAL_CHARS, password):
        return "Password must contain at least one special character."

    if sum(c.isdigit() for c in password) > 3:
        return "Password must not contain more than 3 digits."

    return None


def login_page():

    if "auth_token" not in st.session_state:
        st.session_state.auth_token = None

    st.markdown(
        '<div class="login-title">LitAgentAI</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="login-subtitle">AI-Powered Research Paper Discovery</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    st.markdown(
        """
        <div class="tab-row">
            <div class="tab-active">
                Sign In
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("login_form"):

        email = st.text_input(
            "Email",
            placeholder="you@example.com",
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="••••••••",
        )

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
                    st.session_state.logged_in = True
                    st.rerun()

                else:

                    st.error(result)

    # -------------------------
    # REGISTER LINK
    # -------------------------

    register_html = """
    <div style="
        display:flex;
        justify-content:center;
        align-items:center;
        gap:6px;
        margin-top:20px;
        margin-bottom:10px;
        font-size:15px;
    ">
        <span>Don't have an account?</span>
        <a
            href="?page=register"
            target="_self"
            style="
                color:#ff4b4b;
                font-weight:600;
                text-decoration:none;
            "
        >
            Register
        </a>
    </div>
    """

    # Prevent Streamlit from rendering indented HTML as code
    register_html = "\n".join(
        line.strip()
        for line in register_html.strip("\n").splitlines()
    )

    st.markdown(
        register_html,
        unsafe_allow_html=True
    )

    # Navigate to register page
    if st.query_params.get("page") == "register":
        st.session_state.page = "register"
        st.query_params.clear()
        st.rerun()

    # =========================
    # FORGOT PASSWORD
    # =========================

    st.markdown(
        '<div class="forgot-link">',
        unsafe_allow_html=True,
    )

    if st.button(
        "Forgot Password?",
        key="forgot_pw",
    ):
        st.switch_page("pages/forgot_password.py")

    st.markdown(
        "</div>",
        unsafe_allow_html=True,
    )