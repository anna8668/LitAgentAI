from pathlib import Path

import streamlit as st


def header(title: str, subtitle: str):
    st.title(title)
    st.caption(subtitle)
    st.divider()


def load_css(path: str = "assets/styles.css"):
    css_path = Path(path)
    if css_path.exists():
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)