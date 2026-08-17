import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Scholarship 2026 — Registration",
    page_icon="🎓",
    layout="centered"
)

# Hide Streamlit's default chrome so the card looks like a standalone page
st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .block-container {padding-top: 1rem; padding-bottom: 1rem;}
    </style>
    """,
    unsafe_allow_html=True
)

html_path = Path(__file__).parent / "scholarship-2026.html"
html_content = html_path.read_text(encoding="utf-8")

components.html(html_content, height=1500, scrolling=True)
