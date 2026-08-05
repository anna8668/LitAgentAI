import streamlit as st


def load_css():
    st.markdown(
        """
        <style>

        /* Main app background */
        .stApp {
            background-color: #0e1117;
        }

        /* Main container */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1400px;
        }

        /* Input fields */
        .stTextInput input {
            border-radius: 8px;
        }

        /* Select box */
        .stSelectbox > div > div {
            border-radius: 8px;
        }

        /* Buttons */
        .stButton > button,
        .stFormSubmitButton > button {
            border-radius: 8px;
            font-weight: 600;
            min-height: 45px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )


def header(title: str, subtitle: str):
    st.markdown(
        f"""
        <h1 style='margin-bottom:0'>
            {title}
        </h1>

        <p style='color:gray;font-size:18px'>
            {subtitle}
        </p>
        """,
        unsafe_allow_html=True,
    )