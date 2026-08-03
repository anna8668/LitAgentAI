import streamlit as st


def header(title: str, subtitle: str):

    st.title(title)
    st.caption(subtitle)
    st.divider()