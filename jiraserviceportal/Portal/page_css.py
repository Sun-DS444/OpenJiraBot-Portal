import streamlit as st
from Portal.theme import THEME_COLORS

def provide_animated_css(_st:st):
    theme = _st.session_state.theme
    colors = THEME_COLORS[theme]
    bg = colors["bg"]
    fg = colors["fg"]
    accent = colors["accent"]
    sidebar_bg = colors["sidebar"]
    animated_css = f"""
    <style>
    /* Animated star-gazing background */
    @keyframes skyFlow {{
    0% {{ background-position: 0% 50%; }}
    50% {{ background-position: 100% 50%; }}
    100% {{ background-position: 0% 50%; }}
    }}

    @keyframes twinkle {{
    0%, 100% {{ opacity: 0.8; }}
    50% {{ opacity: 1; }}
    }}

    [data-testid="stAppViewContainer"] {{
        background: radial-gradient(ellipse at bottom, #020111 0%, #000000 100%), {bg};
        background-size: 200% 200%;
        animation: skyFlow 60s ease-in-out infinite;
        color: {fg};
        position: relative;
    }}

    [data-testid="stAppViewContainer"]::before {{
        content: "";
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background-image:
        radial-gradient(1px 1px at 10% 20%, rgba(255,255,255,0.8) 50%, transparent 50%),
        radial-gradient(1px 1px at 30% 80%, rgba(255,255,255,0.7) 50%, transparent 50%),
        radial-gradient(1px 1px at 70% 50%, rgba(255,255,255,0.9) 50%, transparent 50%),
        radial-gradient(1px 1px at 90% 30%, rgba(255,255,255,0.85) 50%, transparent 50%);
        animation: twinkle 4s infinite ease-in-out alternate;
        z-index: 0;
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar_bg} !important;
        color: {fg} !important;
        z-index: 10;
    }}

    .model-status {{
        position: fixed;
        top: 15px;
        left: 15px;
        background: rgba(0, 123, 255, 0.85);
        padding: 8px 16px;
        border-radius: 10px;
        font-weight: 600;
        color: white;
        box-shadow: 0 0 15px rgba(0,0,0,0.4);
        z-index: 999;
    }}

    h1, p, label {{
        color: {fg} !important;
    }}

    .stButton>button {{
        background: linear-gradient(135deg,{accent},#00b4d8);
        color: white;
        font-weight: 600;
        border-radius: 8px;
    }}

    input {{
        background-color: rgba(255,255,255,0.1);
        color: white;
        border-radius: 6px;
    }}
    #MainMenu, footer, header {{visibility: hidden;}}
    </style>
    <div class="model-status">✅ AI model ready!</div>
    """
    return animated_css