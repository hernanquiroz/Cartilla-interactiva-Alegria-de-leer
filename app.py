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
    exact_names = [
        "portada.jpg",
        "portada.jpeg",
        "portada.png",
        "portada.webp",
        "1000300108.jpg",
        "1000300108.jpeg",
        "1000300108.png",
    ]
    candidates = [BASE_DIR / name for name in exact_names if (BASE_DIR / name).exists()]

    if not candidates:
        for pattern in ("*portada*", "*1000300108*"):
            matches = sorted(
                p for p in BASE_DIR.glob(pattern)
                if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
            )
            if matches:
                candidates = matches
                break

    if not candidates:
        return ""

    cover_path = candidates[0]
    mime = mimetypes.guess_type(cover_path.name)[0] or "image/jpeg"
    encoded = base64.b64encode(cover_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


html_path = BASE_DIR / "index.html"
html_content = html_path.read_text(encoding="utf-8")

cover_uri = find_cover_data_uri()
bootstrap_script = (
    f"<script>window.__COVER_IMAGE__ = {json.dumps(cover_uri)};</script>"
)

if "</head>" in html_content:
    html_content = html_content.replace("</head>", f"{bootstrap_script}\n</head>", 1)
else:
    html_content = bootstrap_script + html_content

components.html(html_content, height=1360, scrolling=True)
