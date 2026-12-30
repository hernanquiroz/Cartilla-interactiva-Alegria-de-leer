import base64
import mimetypes
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="La Alegría de Leer Interactiva — Libro Primero",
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

base_dir = Path(__file__).parent
html_content = (base_dir / "index.html").read_text(encoding="utf-8")

candidates = [
    "portada.jpg",
    "portada.jpeg",
    "portada.png",
    "portada.webp",
    "1000300108.jpg",
]
cover_uri = "portada.jpg"
for name in candidates:
    p = base_dir / name
    if p.exists():
        mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        cover_uri = f"data:{mime};base64,{b64}"
        break

html_content = html_content.replace(
    'id="coverCanvas"',
    f'id="coverCanvas" data-cover-src="{cover_uri}"',
)
html_content = html_content.replace("portada.jpg", cover_uri)

components.html(html_content, height=1320, scrolling=True)
