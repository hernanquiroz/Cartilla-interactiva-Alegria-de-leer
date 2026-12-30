import base64
import json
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
        .block-container { padding: 0.35rem 0.5rem; max-width: 100%; }
        header[data-testid="stHeader"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).parent


def find_cover_data_uri() -> str:
    priority = [
        BASE_DIR / "portada.jpg",
        BASE_DIR / "portada.jpeg",
        BASE_DIR / "portada.png",
        BASE_DIR / "portada.webp",
        BASE_DIR / "1000300108.jpg",
    ]
    for p in priority:
        if p.exists() and p.is_file():
            mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{b64}"

    # Buscar cualquier imagen en el repo o subcarpetas (ej. assets/, img/)
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    matches = sorted(
        p for p in BASE_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in exts and "cover" in p.name.lower()
        or p.is_file() and p.suffix.lower() in exts and ("1000300108" in p.name or "portada" in p.name.lower())
    )
    if not matches:
        matches = sorted(p for p in BASE_DIR.rglob("*") if p.is_file() and p.suffix.lower() in exts)

    if matches:
        p = matches[0]
        mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        return f"data:{mime};base64,{b64}"

    return ""


html_path = BASE_DIR / "index.html"
html_content = html_path.read_text(encoding="utf-8")

cover_uri = find_cover_data_uri()
bootstrap = f"<script>window.__COVER_IMAGE__ = {json.dumps(cover_uri)};</script>"
html_content = html_content.replace("</head>", f"{bootstrap}\n</head>", 1) if "</head>" in html_content else bootstrap + html_content

components.html(html_content, height=1360, scrolling=True)
