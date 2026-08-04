import streamlit as st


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