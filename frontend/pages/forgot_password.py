import streamlit as st
from api_client import forgot_password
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
st.title("Forgot Password")

email = st.text_input("Email")

if st.button("Send Reset Token"):
    if not email:
        st.error("Please enter your email.")
    else:
        success, result = forgot_password(email)

        if success:
            st.success(result["message"])


        else:
            st.error(result)