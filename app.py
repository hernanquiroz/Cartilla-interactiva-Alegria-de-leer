import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="La Alegría de Leer Interactiva — Cartilla Completa",
    page_icon="📘",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container { padding: 0.4rem 0.6rem; max-width: 100%; }
        header[data-testid="stHeader"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

html_content = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html_content, height=1320, scrolling=True)
