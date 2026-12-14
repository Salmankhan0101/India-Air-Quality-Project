import streamlit as st

def apply_style():
    """Call this once, right after st.set_page_config(...)."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    html, body, [class*="st-"] { font-family: 'Poppins', sans-serif; }

    /* Main background: deep night sky to teal horizon */
    .stApp {
        background: linear-gradient(160deg, #0B1E3A 0%, #12305A 55%, #1B6B7A 100%);
        background-attachment: fixed;
    }
    header[data-testid="stHeader"] { background: transparent; }
    #MainMenu, footer { visibility: hidden; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: rgba(8, 20, 40, 0.75);
        backdrop-filter: blur(8px);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    /* Titles */
    h1 { font-weight: 700; letter-spacing: -0.5px; }
    h1, h2, h3 { color: #FFFFFF; }

    /* Metric / result cards */
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.14);
        border-radius: 16px;
        padding: 16px 18px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    }
    div[data-testid="stMetricValue"] { color: #7DD3FC; font-weight: 700; }

    /* Buttons */
    .stButton > button, .stFormSubmitButton > button {
        background: linear-gradient(90deg, #38BDF8, #22D3A6);
        color: #062033; font-weight: 600; border: none;
        border-radius: 12px; padding: 0.6rem 1.6rem;
        transition: transform .15s ease, box-shadow .15s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(56,189,248,0.45);
        color: #062033;
    }

    /* Inputs */
    div[data-baseweb="select"] > div, .stNumberInput input, .stTextInput input {
        background: rgba(255,255,255,0.08) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
    }
    </style>
    """, unsafe_allow_html=True)
