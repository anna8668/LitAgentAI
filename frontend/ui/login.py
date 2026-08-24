import re
import streamlit as st

from api_client import login
from ui.components import header, load_css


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
#MainMenu, footer, header {
    visibility: hidden;
}
.glass-card {
    background: rgba(255,255,255,0.04);
    border:1px solid rgba(255,255,255,0.08);
    border-radius:16px;
    backdrop-filter:blur(12px);
    padding:2.4rem;
    box-shadow:0 8px 32px rgba(0,0,0,0.35);
    height: 100%;
    display:flex;
    flex-direction:column;
    justify-content:center;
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


_ILLUSTRATION_SVG = """
<svg width="72" height="72" viewBox="0 0 90 90" fill="none" xmlns="http://www.w3.org/2000/svg">
    <rect x="16" y="12" width="42" height="56" rx="5" fill="rgba(255,255,255,0.08)" stroke="#9b9bdf" stroke-width="1.5"/>
    <line x1="25" y1="25" x2="49" y2="25" stroke="#c9c9f2" stroke-width="2" stroke-linecap="round"/>
    <line x1="25" y1="33" x2="49" y2="33" stroke="#c9c9f2" stroke-width="2" stroke-linecap="round"/>
    <line x1="25" y1="41" x2="41" y2="41" stroke="#c9c9f2" stroke-width="2" stroke-linecap="round"/>
    <circle cx="58" cy="58" r="15" fill="rgba(120,120,255,0.18)" stroke="#ffffff" stroke-width="2.5"/>
    <line x1="68.5" y1="68.5" x2="79" y2="79" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
</svg>
"""


def _flatten(html: str) -> str:
    return "\n".join(line.strip() for line in html.strip("\n").splitlines())


def _render_theme_panel():
    panel_html = f"""
    <div style="background: radial-gradient(circle at 20% 15%, #3a3a8a 0%, #1c1c3d 55%, #101024 100%); border-radius: 22px; padding: 3rem 2.4rem; min-height: 680px; height: 100%; display: flex; flex-direction: column; justify-content: center; position: relative; overflow: hidden;">
        <div style="position:absolute; top:-60px; right:-60px; width:200px; height:200px; border-radius:50%; background: rgba(120,120,255,0.15);"></div>
        <div style="position:absolute; bottom:-80px; left:-40px; width:220px; height:220px; border-radius:50%; background: rgba(255,255,255,0.05);"></div>
        <div style="position:relative; z-index:1;">
            <div style="display:inline-flex; align-items:center; justify-content:center; background:rgba(255,255,255,0.1); border-radius:14px; width:72px; height:72px; margin-bottom:1.5rem;">{_ILLUSTRATION_SVG}</div>
            <h1 style="color:#ffffff; font-size:2.1rem; font-weight:800; line-height:1.25; margin:0 0 0.8rem 0;">Welcome Back,<br/>Researcher.</h1>
            <p style="color:#c3c3ef; font-size:1rem; line-height:1.55; margin:0; max-width:380px;">Log in to continue exploring papers, generating summaries, and managing your research library.</p>
        </div>
    </div>
    """
    st.markdown(_flatten(panel_html), unsafe_allow_html=True)


def login_page():
    load_css()

    if "auth_token" not in st.session_state:
        st.session_state.auth_token = None

    col_left, col_right = st.columns([1, 1.05], gap="large")

    with col_left:
        _render_theme_panel()

    with col_right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        header("LitAgentAI", "AI-Powered Research Paper Discovery")

        st.markdown(
            """
            <div class="tab-row">
                <div class="tab-active">Sign In</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.form("login_form"):
            email = st.text_input(
                "Email",
                value=st.session_state.get("login_email", ""),
                placeholder="you@example.com",
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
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

        register_html = """
        <div style="display:flex;justify-content:center;align-items:center;gap:6px;margin-top:20px;margin-bottom:10px;font-size:15px;">
            <span>Don't have an account?</span>
            <a href="?page=register" target="_self" style="color:#ff4b4b;font-weight:600;text-decoration:none;">Register</a>
        </div>
        """
        st.markdown(_flatten(register_html), unsafe_allow_html=True)

        if st.query_params.get("page") == "register":
            st.session_state.page = "register"
            st.query_params.clear()
            st.rerun()

        st.markdown('<div class="forgot-link">', unsafe_allow_html=True)
        if st.button("Forgot Password?", key="forgot_pw"):
            st.switch_page("pages/forgot_password.py")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)