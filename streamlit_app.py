"""Sharadhi lotus: shows lotus.html edge to edge in a Streamlit page."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Sharadhi lotus", page_icon="🪷", layout="wide")

# Let the lotus fill the whole window.
st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer {display: none}
    html, body, .stApp {background: #090a24; overflow: hidden}
    .block-container, [data-testid="stMainBlockContainer"] {padding: 0; max-width: none}
    iframe {position: fixed; inset: 0; width: 100vw !important; height: 100dvh !important; border: 0; z-index: 10}
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(Path(__file__).parent / "lotus.html", height=800)
