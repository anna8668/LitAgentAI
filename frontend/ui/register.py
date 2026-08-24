import re

import streamlit as st

from ui.components import header, load_css
from services.auth_service import register_user
from utils.api import ApiError


NAME_REGEX = r"^[A-Za-z ]+$"
PHONE_REGEX = r"^[6-9]\d{9}$"
EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

ROLES = [
    "Student",
    "Research Scholar",
    "Professor / Faculty",
    "Industry Researcher",
    "Other",
]

PASSWORD_RULES = {
    "At least 8 characters": lambda p: len(p) >= 8,
    "One uppercase letter": lambda p: re.search(r"[A-Z]", p) is not None,
    "One lowercase letter": lambda p: re.search(r"[a-z]", p) is not None,
    "One digit": lambda p: re.search(r"\d", p) is not None,
    "One special character": lambda p: re.search(
        r'[!@#$%^&*(),.?":{}|<>]', p
    ) is not None,
}

DEFAULTS = {
    "first_name": "",
    "middle_name": "",
    "last_name": "",
    "email": "",
    "phone_number": "",
    "institution": "",
}

FEATURES = [
    ("🔍", "Smart Search", "Type a topic and instantly surface the most relevant research papers."),
    ("🤖", "AI Summaries", "Let AI digest long papers into clear, quick takeaways."),
    ("📚", "Organized Library", "Save, tag, and revisit papers whenever you need them."),
]


def _inject_field_fixes():
    """Fix Streamlit's built-in 'Press Enter to submit form' hint overlapping
    the password show/hide icon inside forms."""
    st.markdown(
        """
        <style>
        /* The hint text isn't needed - there's already a visible submit
           button, and it visually collides with the eye icon. */
        div[data-testid="InputInstructions"] {
            display: none;
        }
        /* Give password fields enough right padding so the value/placeholder
           never sits under the show/hide icon. */
        div[data-testid="stTextInput"] input[type="password"] {
            padding-right: 2.75rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _init_state():
    """Persist text field values across reruns so users don't lose input
    when a validation error forces a rerun."""
    for key, value in DEFAULTS.items():
        st.session_state.setdefault(f"reg_{key}", value)


def _password_strength(password: str) -> tuple[int, str, str]:
    """Return (score 0-5, label, color) for the password strength meter."""
    score = sum(check(password) for check in PASSWORD_RULES.values())
    if not password:
        return 0, "", "#e0e0e0"
    if score <= 2:
        return score, "Weak", "#e74c3c"
    if score <= 4:
        return score, "Medium", "#f39c12"
    return score, "Strong", "#2ecc71"


def _flatten(html: str) -> str:
    """Strip leading whitespace from every line before handing HTML to
    st.markdown. Streamlit's Markdown parser treats any line indented
    4+ spaces as a code block, which otherwise makes nested <div> markup
    render as literal text instead of HTML."""
    return "\n".join(line.strip() for line in html.strip("\n").splitlines())


# Small inline illustration: a document with a magnifying glass over it,
# standing in for "search across research papers".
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


def _render_theme_panel():
    """Left-hand branding / theme panel explaining what LitAgentAI does."""

    features_html = ""
    for icon, title, desc in FEATURES:
        features_html += f"""
        <div style="display:flex; align-items:flex-start; gap:0.9rem; margin-bottom:1.4rem;">
            <div style="font-size:1.3rem; background:rgba(255,255,255,0.08); border-radius:10px; width:42px; height:42px; min-width:42px; display:flex; align-items:center; justify-content:center;">{icon}</div>
            <div>
                <div style="font-weight:600; font-size:1rem; color:#ffffff;">{title}</div>
                <div style="font-size:0.85rem; color:#c3c3ef; line-height:1.4;">{desc}</div>
            </div>
        </div>
        """

    panel_html = f"""
    <div style="background: radial-gradient(circle at 20% 15%, #3a3a8a 0%, #1c1c3d 55%, #101024 100%); border-radius: 22px; padding: 3rem 2.4rem; min-height: 680px; height: 100%; display: flex; flex-direction: column; justify-content: center; position: relative; overflow: hidden;">
        <div style="position:absolute; top:-60px; right:-60px; width:200px; height:200px; border-radius:50%; background: rgba(120,120,255,0.15);"></div>
        <div style="position:absolute; bottom:-80px; left:-40px; width:220px; height:220px; border-radius:50%; background: rgba(255,255,255,0.05);"></div>
        <div style="position:relative; z-index:1;">
            <div style="display:inline-flex; align-items:center; justify-content:center; background:rgba(255,255,255,0.1); border-radius:14px; width:72px; height:72px; margin-bottom:1.5rem;">{_ILLUSTRATION_SVG}</div>
            <h1 style="color:#ffffff; font-size:2.1rem; font-weight:800; line-height:1.25; margin:0 0 0.8rem 0;">Discover Research,<br/>Instantly.</h1>
            <p style="color:#c3c3ef; font-size:1rem; line-height:1.55; margin:0 0 2.2rem 0; max-width:380px;">LitAgentAI is your AI research companion — search any topic and get the papers, summaries, and insights that matter.</p>
            {features_html}
        </div>
    </div>
    """

    st.markdown(_flatten(panel_html), unsafe_allow_html=True)


def register_page():
    load_css()
    _inject_field_fixes()
    _init_state()

    col_left, col_right = st.columns([1, 1.05], gap="large")

    with col_left:
        _render_theme_panel()

    with col_right:
        header(
            "📝 Create Account",
            "Create your LitAgentAI account to start exploring research papers."
        )

        st.caption("Fields marked with * are required.")

        with st.form("register_form"):

            # -------------------------
            # NAME
            # -------------------------
            st.markdown("**Name**")

            name_col1, name_col2 = st.columns(2)

            with name_col1:
                first_name = st.text_input(
                    "First Name *",
                    placeholder="Enter first name",
                    key="reg_first_name",
                )

            with name_col2:
                middle_name = st.text_input(
                    "Middle Name",
                    placeholder="Enter middle name (optional)",
                    key="reg_middle_name",
                )

            last_name = st.text_input(
                "Last Name *",
                placeholder="Enter last name",
                key="reg_last_name",
            )

            st.divider()

            # -------------------------
            # CONTACT
            # -------------------------
            st.markdown("**Contact**")

            email = st.text_input(
                "Email *",
                placeholder="Enter your email",
                key="reg_email",
            )

            phone_number = st.text_input(
                "Phone Number",
                placeholder="Enter 10-digit mobile number (optional)",
                key="reg_phone_number",
            )

            st.divider()

            # -------------------------
            # RESEARCH PROFILE
            # -------------------------
            st.markdown("**Research Profile**")

            role = st.selectbox(
                "Role *",
                ROLES,
                key="reg_role",
            )

            institution = st.text_input(
                "Institution / Organization",
                placeholder="Enter university, college or organization (optional)",
                key="reg_institution",
            )

            st.divider()

            # -------------------------
            # PASSWORD
            # -------------------------
            st.markdown("**Password**")

            password = st.text_input(
                "Password *",
                type="password",
                placeholder="Create a password",
                key="reg_password",
            )

            confirm_password = st.text_input(
                "Confirm Password *",
                type="password",
                placeholder="Re-enter password",
                key="reg_confirm_password",
            )

            # Live strength meter + checklist
            score, label, color = _password_strength(password)
            if password:
                st.progress(score / len(PASSWORD_RULES))
                st.markdown(
                    f"<span style='color:{color}; font-weight:600;'>"
                    f"Password strength: {label}</span>",
                    unsafe_allow_html=True,
                )

                rule_lines = []
                for rule, check in PASSWORD_RULES.items():
                    icon = "✅" if check(password) else "❌"
                    rule_lines.append(f"{icon} {rule}")
                st.caption(" • ".join(rule_lines))

            if confirm_password and password != confirm_password:
                st.caption("⚠️ Passwords do not match yet.")
            elif confirm_password and password == confirm_password:
                st.caption("✅ Passwords match")

            submitted = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )


        # -------------------------
        # LOGIN LINK
        # -------------------------

        login_html = """
        <div style="display:flex; justify-content:center; align-items:center; gap:6px; margin-top:20px; margin-bottom:10px; font-size:15px;">
            <span>Already have an account?</span>
            <a href="?page=login" target="_self" style="color:#ff4b4b; font-weight:600; text-decoration:none;">Log in</a>
        </div>
        """

        st.markdown(
            _flatten(login_html),
            unsafe_allow_html=True
        )

        # Handle login navigation
        if st.query_params.get("page") == "login":
            st.session_state.page = "login"
            st.query_params.clear()
            st.rerun()

        if not submitted:
            return
         
    # ==========================================
    # VALIDATION (collect every error, not just the first)
    # ==========================================

    first_name = first_name.strip()
    middle_name = middle_name.strip()
    last_name = last_name.strip()
    email = email.strip()
    phone_number = phone_number.strip()
    institution = institution.strip()

    errors = []

    # Required fields
    if not first_name:
        errors.append("First name is required.")
    if not last_name:
        errors.append("Last name is required.")
    if not email:
        errors.append("Email is required.")
    if not password:
        errors.append("Password is required.")
    if not confirm_password:
        errors.append("Please confirm your password.")

    # First name
    if first_name:
        if not re.fullmatch(NAME_REGEX, first_name):
            errors.append("First name should contain only alphabets and spaces.")
        elif len(first_name) < 2 or len(first_name) > 50:
            errors.append("First name must be between 2 and 50 characters.")

    # Middle name
    if middle_name:
        if not re.fullmatch(NAME_REGEX, middle_name):
            errors.append("Middle name should contain only alphabets and spaces.")
        elif len(middle_name) > 50:
            errors.append("Middle name cannot exceed 50 characters.")

    # Last name
    if last_name:
        if not re.fullmatch(NAME_REGEX, last_name):
            errors.append("Last name should contain only alphabets and spaces.")
        elif len(last_name) > 50:
            errors.append("Last name cannot exceed 50 characters.")

    # Email
    if email and not re.fullmatch(EMAIL_REGEX, email):
        errors.append("Please enter a valid email address.")

    # Phone
    if phone_number and not re.fullmatch(PHONE_REGEX, phone_number):
        errors.append("Phone number must be a valid 10-digit Indian mobile number.")

    # Password
    if password:
        failed_rules = [
            rule for rule, check in PASSWORD_RULES.items() if not check(password)
        ]
        if failed_rules:
            errors.append(
                "Password requirements not met: " + ", ".join(failed_rules)
            )

    # Confirm password
    if password and confirm_password and password != confirm_password:
        errors.append("Password and confirm password do not match.")

    if errors:
        for err in errors:
            st.error(err)
        return

    # ==========================================
    # SEND DATA TO BACKEND
    # ==========================================

    with st.spinner("Creating your account..."):

        try:

            response = register_user(
                first_name=first_name,
                middle_name=middle_name or None,
                last_name=last_name,
                email=email,
                phone_number=phone_number or None,
                role=role,
                institution=institution or None,
                password=password,
                confirm_password=confirm_password,
            )

        except ApiError as e:
            st.error(e.message)
            return

    # ==========================================
    # ACCOUNT CREATED - SEND USER TO LOGIN
    # ==========================================
    # We deliberately do NOT call set_auth() here. Registration alone
    # should not log the user in - they need to log in explicitly with
    # their email and password, which then takes them to the dashboard.

    st.success(
        "Account created successfully! Please log in to continue."
    )

    # Prefill the login form's email field so the user doesn't have to
    # retype it. Adjust this key to match whatever session_state key
    # login_page.py actually reads for its email input.
    st.session_state["login_email"] = email

    # Clear stored form values now that account creation succeeded
    for key in DEFAULTS:
        st.session_state.pop(f"reg_{key}", None)

    st.session_state.page = "login"
    st.rerun()