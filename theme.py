"""
theme.py
--------
Job: hold every bit of "look and feel" for the app in one place -
     the space/galaxy background, the chat bubble restyle, and the
     animated "scanning" widget shown while the RAG pipeline works.

Why it's a separate file: app.py stays readable as pure logic;
this file is pure presentation. Import the two functions below
into app.py and call them where noted.
"""

import streamlit as st

# ------------------------------------------------------------------
# Design tokens - change these six values to re-theme the whole app
# ------------------------------------------------------------------
VOID        = "#0A0B14"   # page background, near-black
DEEP_SPACE  = "#141726"   # panel / card background
NEBULA      = "#8B5FBF"   # primary accent (violet)
COMET       = "#4FD8E8"   # secondary accent (cyan) - used for the "scan"
STARLIGHT   = "#F0EFF7"   # main text color
EMBER       = "#F2994A"   # warm accent - user's own messages / send button

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&display=swap');

:root {{
    --void: {VOID};
    --deep-space: {DEEP_SPACE};
    --nebula: {NEBULA};
    --comet: {COMET};
    --starlight: {STARLIGHT};
    --ember: {EMBER};
}}

/* ---------- base page ---------- */
html, body, [data-testid="stAppViewContainer"], .stApp {{
    background: var(--void) !important;
    color: var(--starlight);
    font-family: 'Inter', sans-serif;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

/* ---------- animated starfield + nebula glow (the "galaxy atmosphere") ---------- */
[data-testid="stAppViewContainer"]::before {{
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background-image:
        radial-gradient(2px 2px at 10% 20%, #ffffff 100%, transparent 0),
        radial-gradient(2px 2px at 80% 10%, #ffffff 100%, transparent 0),
        radial-gradient(1px 1px at 30% 70%, #ffffff 100%, transparent 0),
        radial-gradient(1.5px 1.5px at 60% 40%, #ffffff 100%, transparent 0),
        radial-gradient(1px 1px at 90% 60%, #ffffff 100%, transparent 0),
        radial-gradient(1.5px 1.5px at 45% 85%, #ffffff 100%, transparent 0),
        radial-gradient(1px 1px at 15% 55%, #ffffff 100%, transparent 0),
        radial-gradient(2px 2px at 70% 80%, #ffffff 100%, transparent 0);
    background-repeat: repeat;
    background-size: 600px 600px;
    animation: twinkle 6s ease-in-out infinite alternate;
    opacity: 0.5;
}}

[data-testid="stAppViewContainer"]::after {{
    content: "";
    position: fixed;
    inset: -20%;
    z-index: 0;
    pointer-events: none;
    background:
        radial-gradient(circle at 20% 30%, rgba(139, 95, 191, 0.25), transparent 40%),
        radial-gradient(circle at 80% 70%, rgba(79, 216, 232, 0.15), transparent 45%);
    filter: blur(40px);
    animation: drift 25s ease-in-out infinite alternate;
}}

@keyframes twinkle {{
    from {{ opacity: 0.35; }}
    to   {{ opacity: 0.65; }}
}}
@keyframes drift {{
    from {{ transform: translate(0, 0) scale(1); }}
    to   {{ transform: translate(3%, -3%) scale(1.05); }}
}}

/* make sure real content sits above the background layers */
[data-testid="stAppViewContainer"] > .main {{
    position: relative;
    z-index: 1;
}}

/* ---------- title ---------- */
h1 {{
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    background: linear-gradient(90deg, var(--starlight), var(--comet));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    letter-spacing: 0.5px;
}}
[data-testid="stCaptionContainer"] {{
    color: #A9A6C4 !important;
}}

/* ---------- file uploader ---------- */
[data-testid="stFileUploaderDropzone"] {{
    background: var(--deep-space) !important;
    border: 1px solid rgba(139, 95, 191, 0.4) !important;
    border-radius: 12px !important;
}}

/* ---------- chat bubbles ---------- */
[data-testid="stChatMessage"] {{
    background: var(--deep-space);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
    padding: 0.5rem 0.75rem;
    margin-bottom: 0.5rem;
}}

/* ---------- chat input ---------- */
[data-testid="stChatInput"] textarea {{
    background: var(--deep-space) !important;
    color: var(--starlight) !important;
    border: 1px solid rgba(139, 95, 191, 0.4) !important;
    border-radius: 12px !important;
}}
[data-testid="stChatInput"] button {{
    background: var(--ember) !important;
}}

/* respect users who don't want motion */
@media (prefers-reduced-motion: reduce) {{
    [data-testid="stAppViewContainer"]::before,
    [data-testid="stAppViewContainer"]::after {{
        animation: none !important;
    }}
}}
</style>
"""


def inject_theme():
    """Call this once, near the top of app.py, right after st.set_page_config()."""
    st.markdown(CSS, unsafe_allow_html=True)


def scanning_animation_html(label: str) -> str:
    """
    Returns the HTML for the 'scanning the galaxy' animation:
    a rotating ring with an orbiting comet, meant to visualise the
    retrieval/generation step. Render it with:

        placeholder = st.empty()
        placeholder.markdown(scanning_animation_html("Searching..."), unsafe_allow_html=True)
        ... do the slow work ...
        placeholder.empty()   # remove it once done
    """
    return f"""
    <style>
    .scan-wrap {{
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 10px 4px;
    }}
    .scan-ring {{
        position: relative;
        width: 34px;
        height: 34px;
        border-radius: 50%;
        border: 2px solid rgba(139, 95, 191, 0.25);
        border-top-color: {COMET};
        animation: spin 1.1s linear infinite;
    }}
    .scan-ring::after {{
        content: "";
        position: absolute;
        top: -3px;
        left: 50%;
        width: 6px;
        height: 6px;
        margin-left: -3px;
        background: {COMET};
        border-radius: 50%;
        box-shadow: 0 0 8px 2px {COMET};
    }}
    .scan-label {{
        font-family: 'Space Grotesk', sans-serif;
        color: {STARLIGHT};
        font-size: 0.95rem;
    }}
    @keyframes spin {{
        to {{ transform: rotate(360deg); }}
    }}
    </style>
    <div class="scan-wrap">
        <div class="scan-ring"></div>
        <div class="scan-label">{label}</div>
    </div>
    """
