from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Digital Audit Monitoring | KAP ATP",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"] {
            display: none;
        }
        iframe {
            border: none;
            width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"

if not html_path.exists():
    st.error("File index.html tidak ditemukan di folder yang sama dengan app.py.")
    st.stop()

html_content = html_path.read_text(encoding="utf-8")

components.html(
    html_content,
    height=980,
    scrolling=True,
)