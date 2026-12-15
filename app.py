import streamlit as st
import pandas as pd
from datetime import date
import uuid
import time
import urllib.parse
import nepali_datetime
import plotly.express as px
from streamlit_gsheets import GSheetsConnection

# ==========================================
# 1. DEVICE DETECTION & PAGE CONFIGURATION
# ==========================================
user_agent = st.context.headers.get("User-Agent", "")
is_mobile = any(x in user_agent for x in ["Mobile", "Android", "iPhone", "iPad"])

st.set_page_config(
    page_title="Sarangi Media House Pvt. Ltd. | Studio OS v2",
    page_icon=":material/movie_filter:",
    layout="wide",
    initial_sidebar_state="collapsed" if is_mobile else "expanded"
)

# ==========================================
# 2. LUXURY OBSIDIAN & CHAMPAGNE-GOLD STUDIO UI
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        font-variant-numeric: tabular-nums;
    }

    .stApp {
        background: radial-gradient(circle at top right, #161B26 0%, #0B0C10 58%);
        color: #F3F4F6;
    }

    h1, h2 {
        font-family: 'Playfair Display', Georgia, serif !important;
        color: #F9FAFB !important;
        font-weight: 700 !important;
        letter-spacing: 0.01em;
    }

    h3, h4 {
        color: #F9FAFB !important;
        font-weight: 600 !important;
        letter-spacing: -0.01em;
    }

    /* Executive Brand Header */
    .brand-header {
        background: linear-gradient(135deg, #121620 0%, #191F2D 100%);
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-radius: 14px;
        padding: 18px 24px;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
    }

    .brand-title {
        font-family: 'Playfair Display', Georgia, serif;
        color: #D4AF37;
        font-size: 1.45rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .brand-subtitle {
        color: #9CA3AF;
        font-size: 0.82rem;
        margin: 4px 0 0 0;
        letter-spacing: 0.02em;
    }

    .badge-gold {
        background: rgba(212, 175, 55, 0.14);
        color: #E5C158;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 600;
        letter-spacing: 0.1em;
        border: 1px solid rgba(212, 175, 55, 0.42);
    }

    /* Metric KPI Cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #131722 0%, #0E1118 100%);
        border: 1px solid rgba(212, 175, 55, 0.22);
        border-radius: 12px;
        padding: 16px 18px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35);
        transition: border-color 0.2s ease, transform 0.2s ease;
    }

    div[data-testid="stMetric"]:hover {
        border-color: rgba(212, 175, 55, 0.5);
        transform: translateY(-1px);
    }

    div[data-testid="stMetricLabel"] {
        color: #9CA3AF !important;
        font-size: 0.75rem !important;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #F9FAFB !important;
        font-weight: 700 !important;
    }

    /* Primary Champagne-Gold Buttons */
    .stButton > button[kind="primary"],
    .stFormSubmitButton > button[kind="primary"],
    .stDownloadButton > button[kind="primary"] {
        background: linear-gradient(135deg, #D4AF37 0%, #B58E22 100%) !important;
        color: #0B0C10 !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.55rem 1.25rem !important;
        letter-spacing: 0.02em;
        transition: all 0.2s ease;
    }

    .stButton > button[kind="primary"]:hover,
    .stFormSubmitButton > button[kind="primary"]:hover,
    .stDownloadButton > button[kind="primary"]:hover {
        filter: brightness(1.08);
        transform: translateY(-1px);
        box-shadow: 0 4px 14px rgba(212, 175, 55, 0.38);
    }

    /* Secondary Buttons */
    .stButton > button[kind="secondary"] {
        background-color: #151924 !important;
        color: #E5E7EB !important;
        border: 1px solid rgba(212, 175, 55, 0.28) !important;
        border-radius: 8px !important;
    }

    /* Sidebar Navigation Styling */
    section[data-testid="stSidebar"] {
        background-color: #0E1117 !important;
        border-right: 1px solid rgba(212, 175, 55, 0.16);
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] > label {
        background: transparent;
        padding: 9px 12px;
        border-radius: 8px;
        margin-bottom: 3px;
        border-left: 3px solid transparent;
        transition: all 0.18s ease;
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
        background: rgba(212, 175, 55, 0.08);
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"] {
        background: rgba(212, 175, 55, 0.14);
        border-left: 3px solid #D4AF37;
    }
