import streamlit as st
import pandas as pd
from datetime import date, timedelta
import uuid
import time
import json
import re
import os
import urllib.parse
import nepali_datetime
import plotly.express as px
from fpdf import FPDF
from streamlit_gsheets import GSheetsConnection

# ==========================================
# 1. DEVICE DETECTION & PAGE CONFIGURATION
# ==========================================
user_agent = st.context.headers.get("User-Agent", "")
is_mobile = any(x in user_agent for x in ["Mobile", "Android", "iPhone", "iPad"])

st.set_page_config(
    page_title="Sarangi Media House",
    page_icon="Sarangi white logo.png",
    layout="wide",
    initial_sidebar_state="collapsed" if is_mobile else "expanded"
)

# ==========================================
# 2. LUXURY OBSIDIAN & CHAMPAGNE-GOLD STUDIO UI
# ==========================================
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stToolbar"] {visibility: hidden !important;}
    [data-testid="stDecoration"] {display: none !important;}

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

    /* Morning Brief & Anniversary Cards */
    .brief-card {
        background: linear-gradient(145deg, #161B26 0%, #10141D 100%);
        border: 1px solid rgba(212, 175, 55, 0.42);
        border-left: 4px solid #D4AF37;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 12px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35);
    }

    .brief-title {
        color: #E5C158;
        font-size: 1rem;
        font-weight: 700;
        margin: 0 0 6px 0;
    }

    .brief-meta {
        color: #D1D5DB;
        font-size: 0.85rem;
        line-height: 1.55;
        margin: 0;
    }

    /* Deliverable Package Pill Box */
    .deliv-summary-box {
        background: rgba(212, 175, 55, 0.08);
        border: 1px solid rgba(212, 175, 55, 0.28);
        border-radius: 10px;
        padding: 12px 16px;
        margin: 10px 0 14px 0;
        color: #F3F4F6;
        font-size: 0.9rem;
    }

    /* Portfolio Showcase Cards */
    .portfolio-card {
        background: linear-gradient(145deg, #131722 0%, #0E1118 100%);
        border: 1px solid rgba(212, 175, 55, 0.28);
        border-radius: 12px;
        padding: 12px 14px;
        margin-bottom: 12px;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.38);
    }

    .portfolio-cat-pill {
        display: inline-block;
        background: rgba(212, 175, 55, 0.16);
        color: #E5C158;
        border: 1px solid rgba(212, 175, 55, 0.4);
        font-size: 0.7rem;
        font-weight: 600;
        padding: 2px 9px;
        border-radius: 999px;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 6px;
    }

    .portfolio-title {
        font-family: 'Playfair Display', Georgia, serif;
        color: #F9FAFB;
        font-size: 1.05rem;
        font-weight: 700;
        margin: 2px 0 4px 0;
    }

    .portfolio-caption {
        color: #9CA3AF;
        font-size: 0.8rem;
        margin: 0;
    }

    /* Sahit Calendar Grid Cards */
    .sahit-day-card {
        background: linear-gradient(145deg, #131722 0%, #0E1118 100%);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 10px;
        padding: 10px 10px;
        min-height: 112px;
        margin-bottom: 8px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .sahit-day-active {
        border: 1px solid rgba(212, 175, 55, 0.55);
        background: linear-gradient(145deg, #1B1811 0%, #11141D 100%);
        box-shadow: 0 4px 14px rgba(212, 175, 55, 0.12);
    }

    .sahit-day-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }

    .sahit-bs-num {
        font-size: 1.1rem;
        font-weight: 700;
        color: #F9FAFB;
    }

    .sahit-ad-num {
        font-size: 0.72rem;
        color: #9CA3AF;
    }

    .pill-wedding {
        display: inline-block;
        background: rgba(212, 175, 55, 0.18);
        color: #FDE047;
        border: 1px solid rgba(212, 175, 55, 0.45);
        font-size: 0.68rem;
        font-weight: 600;
        padding: 2px 7px;
        border-radius: 6px;
        margin: 2px 0;
    }

    .pill-bratabandha {
        display: inline-block;
        background: rgba(59, 130, 246, 0.18);
        color: #93C5FD;
        border: 1px solid rgba(59, 130, 246, 0.45);
        font-size: 0.68rem;
        font-weight: 600;
        padding: 2px 7px;
        border-radius: 6px;
        margin: 2px 0;
    }

    .pill-pasni {
        display: inline-block;
        background: rgba(16, 185, 129, 0.18);
        color: #6EE7B7;
        border: 1px solid rgba(16, 185, 129, 0.45);
        font-size: 0.68rem;
        font-weight: 600;
        padding: 2px 7px;
        border-radius: 6px;
        margin: 2px 0;
    }

    .pill-booked {
        display: inline-block;
        background: rgba(239, 68, 68, 0.18);
        color: #FCA5A5;
        border: 1px solid rgba(239, 68, 68, 0.4);
        font-size: 0.66rem;
        font-weight: 600;
        padding: 2px 6px;
        border-radius: 5px;
        margin-top: 3px;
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
        font-size: 1.55rem !important;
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

    /* Dividers, Forms, Expanders & Tables */
    hr {
        border-color: rgba(212, 175, 55, 0.16) !important;
    }

    div[data-testid="stForm"], div[data-testid="stExpander"] {
        background-color: #11151E;
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 12px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid rgba(212, 175, 55, 0.18);
        border-radius: 10px;
        overflow: hidden;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        font-weight: 500 !important;
        color: #9CA3AF !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #D4AF37 !important;
        border-bottom-color: #D4AF37 !important;
    }

    /* WhatsApp Action Pill */
    .wa-btn {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: linear-gradient(135deg, #1E9E54 0%, #15803D 100%);
        color: #FFFFFF !important;
        font-weight: 600;
        padding: 8px 16px;
        border-radius: 8px;
        text-decoration: none;
        font-size: 0.84rem;
        border: 1px solid rgba(255, 255, 255, 0.15);
        transition: all 0.2s ease;
    }

    .wa-btn:hover {
        filter: brightness(1.1);
        box-shadow: 0 4px 12px rgba(34, 197, 94, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATABASE SCHEMAS, BS/AD HELPERS & GOOGLE SHEETS ENGINE
# ==========================================
conn = st.connection("gsheets", type=GSheetsConnection)

LOGO_FILE_PATH = "Sarangi white logo.png"

BOOKING_COLS = [
    'Booking ID', 'Client', 'Phone', 'Lead Source', 'Category',
    'Primary BS Date', 'Primary AD Date', 'Total', 'Advance', 'Adv Method',
    'Mid Payment', 'Mid Method', 'Final Payment', 'Final Method',
    'Status', 'Deliv Raw', 'Deliv Culled', 'Deliv Edited', 'Deliv Highlight',
    'Deliv FullVideo', 'Deliv Album', 'Deliv Frames', 'Deliv USB', 'Notes'
]

EVENT_COLS = [
    'Event ID', 'Booking ID', 'Client', 'Event Name', 'Side',
    'Venue', 'Report Time', 'BS Date', 'AD Date', 'Event Order', 'Event Status'
]

TX_COLS = [
    'Tx ID', 'Booking ID', 'BS Date', 'Date', 'Type', 'Title',
    'Category', 'Amount', 'Wallet', 'To Wallet', 'Status'
]

CREW_COLS = [
    'Assignment ID', 'Booking ID', 'Client', 'Event Date AD',
    'Event / Side', 'Member Name', 'Role', 'Fee', 'Paid Amount', 'Wallet', 'Payment Status'
]

SETTINGS_COLS = ['Key', 'Value']

DEFAULT_SETTINGS = {
    'CompanyName': 'SARANGI MEDIA HOUSE PVT. LTD.',
    'Address': 'Kathmandu, Nepal',
    'Phone': '+977-9800000000',
    'RegNo': 'OCR-REG-PENDING',
    'PanVatNo': 'PAN-PENDING',
    'MonthlyTarget': '300000'
}

DELIV_FIELDS = [
    ('Deliv Raw', 'Raw Offloaded'),
    ('Deliv Culled', 'Photos Culled'),
    ('Deliv Edited', 'Photos Edited'),
    ('Deliv Highlight', 'Teaser / Highlight'),
    ('Deliv FullVideo', 'Full Event Video'),
    ('Deliv Album', 'Album (Karizma / Medium)'),
    ('Deliv Frames', 'Photo Frames / Canvas'),
    ('Deliv USB', 'Pen Drive Delivered')
]

BOOKING_DELIV_CATALOG = [
    ("Karizma Album", True, 1, "Deliv Album"),
    ("Medium Album", False, 1, "Deliv Album"),
    ("Premium Photo Frame", True, 2, "Deliv Frames"),
    ("Canvas Print", False, 1, "Deliv Frames"),
    ("Pen Drive (USB)", True, 1, "Deliv USB"),
    ("Cinematic Highlight Video", True, 1, "Deliv Highlight"),
    ("Full Event Video", True, 1, "Deliv FullVideo"),
    ("All Edited Photos (Soft Copy)", True, 1, "Deliv Edited"),
]

DEFAULT_SAHIT_RECORDS = []

def _ad_to_bs_str(ad_val):
    """Automatically converts an AD date/string to BS YYYY-MM-DD."""
    try:
        if isinstance(ad_val, str):
            dt = pd.to_datetime(ad_val).date()
        elif hasattr(ad_val, 'date'):
            dt = ad_val.date()
        else:
            dt = ad_val
        return str(nepali_datetime.date.from_datetime_date(dt))
    except Exception:
        return ""

def _bs_to_ad_str(bs_str):
    """Automatically converts a BS YYYY-MM-DD string to AD YYYY-MM-DD."""
    try:
        parts = [int(x) for x in str(bs_str).strip().split("-")]
        if len(parts) == 3:
            return str(nepali_datetime.date(parts[0], parts[1], parts[2]).to_datetime_date())
    except Exception:
        pass
    return ""

def _clean_phone_text(raw_val):
    """Prevents Google Sheets from turning phone numbers into formulas/negative numbers."""
    s = str(raw_val or "").strip()
    if not s or s.lower() == "nan":
        return ""
    if s.startswith("'"):
        s = s[1:].strip()
    if s.startswith("-"):
        s = s[1:].strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s

def _normalize_media_url(raw_url, media_type="Photo"):
    url = str(raw_url or "").strip()
    if not url:
        return ""
    drive_match = re.search(r"drive\.google\.com/(?:file/d/|open\?id=|uc\?id=)([a-zA-Z0-9_-]+)", url)
    if drive_match:
        file_id = drive_match.group(1)
        if media_type == "Photo":
            return f"https://lh3.googleusercontent.com/d/{file_id}=w1600"
        return f"https://drive.google.com/uc?export=download&id={file_id}"
    return url

def _clean_wa_phone(raw_phone):
    digits = "".join(ch for ch in _clean_phone_text(raw_phone) if ch.isdigit())
    if digits and not digits.startswith("977") and len(digits) == 10:
        digits = "977" + digits
    return digits

def _pdf_safe_text(val):
    """Sanitizes text to Latin-1 for standard Helvetica PDF fonts."""
    s = str(val or "").replace("—", "-").replace("–", "-").replace("•", "-").replace("→", "->")
    return s.encode("latin-1", errors="replace").decode("latin-1")

def build_invoice_pdf_bytes(company_cfg, row, sel_client, ev_list_str, pkg_notes_inv, base_total, paid, due):
    """Generates an executive A4 PDF payment receipt/invoice (PAN only, no VAT, BS-first dates)."""
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()

    pdf.set_fill_color(15, 19, 28)
    pdf.rect(0, 0, 210, 42, style="F")
    pdf.set_fill_color(212, 175, 55)
    pdf.rect(0, 42, 210, 1.5, style="F")

    text_x = 14
    if os.path.exists(LOGO_FILE_PATH):
        try:
            pdf.image(LOGO_FILE_PATH, x=14, y=9, h=22)
            text_x = 40
        except Exception:
            text_x = 14

    pdf.set_xy(text_x, 10)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(212, 175, 55)
    pdf.cell(95, 7, _pdf_safe_text(company_cfg["CompanyName"]), ln=1)

    pdf.set_x(text_x)
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(220, 224, 232)
    clean_tel = _clean_phone_text(company_cfg["Phone"])
    pdf.cell(95, 5, _pdf_safe_text(f"{company_cfg['Address']}  |  Tel: {clean_tel}"), ln=1)

    pdf.set_x(text_x)
    pdf.cell(95, 5, _pdf_safe_text(f"Reg No: {company_cfg['RegNo']}  |  PAN No: {company_cfg['PanVatNo']}"), ln=1)

    pdf.set_xy(135, 10)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(61, 7, "PAYMENT RECEIPT", align="R", ln=1)

    pdf.set_x(135)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(212, 175, 55)
    pdf.cell(61, 5, _pdf_safe_text(f"Bill #: SMH-{row['Booking ID']}"), align="R", ln=1)

    pdf.set_x(135)
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(220, 224, 232)
    pdf.cell(61, 5, _pdf_safe_text(f"Date: {nepali_datetime.date.today()} BS ({date.today()} AD)"), align="R", ln=1)

    pdf.set_y(50)
    pdf.set_fill_color(248, 249, 251)
    pdf.set_draw_color(220, 223, 230)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(20, 24, 33)
    pdf.cell(182, 7, "  BILLED TO & PRODUCTION DETAILS", border="LTR", fill=True, ln=1)

    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 50, 60)
    c_ph = _clean_phone_text(row.get("Phone", ""))
    client_phone_txt = f" ({c_ph})" if c_ph else ""
    pdf.multi_cell(182, 6, _pdf_safe_text(f"  Client Name: {sel_client}{client_phone_txt}"), border="LR")
    pdf.multi_cell(182, 6, _pdf_safe_text(f"  Events Covered: {ev_list_str}"), border="LR")
    if pkg_notes_inv and pkg_notes_inv.lower() != "nan":
        pdf.multi_cell(182, 6, _pdf_safe_text(f"  Deliverables: {pkg_notes_inv}"), border="LRB")
    else:
        pdf.cell(182, 2, "", border="LRB", ln=1)

    pdf.ln(7)

    pdf.set_fill_color(15, 19, 28)
    pdf.set_text_color(212, 175, 55)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(132, 9, "  DESCRIPTION", border=1, fill=True)
    pdf.cell(50, 9, "AMOUNT (NPR)  ", border=1, align="R", fill=True, ln=1)

    items = [
        (f"Production Package ({row['Category']})", f"Rs. {base_total:,}", False),
        (f"Booking Advance Paid ({row['Adv Method']})", f"Rs. {int(row['Advance']):,}", False),
        (f"Mid Installment Paid ({row['Mid Method']})", f"Rs. {int(row['Mid Payment']):,}", False),
        (f"Final Installment Paid ({row['Final Method']})", f"Rs. {int(row['Final Payment']):,}", False),
    ]

    pdf.set_draw_color(220, 223, 230)
    for desc, amt_str, is_bold in items:
        pdf.set_font("Helvetica", "B" if is_bold else "", 9.5)
        pdf.set_text_color(25, 30, 40)
        pdf.cell(132, 8.5, _pdf_safe_text(f"  {desc}"), border="LRB")
        pdf.cell(50, 8.5, _pdf_safe_text(f"{amt_str}  "), border="LRB", align="R", ln=1)

    pdf.set_fill_color(242, 244, 248)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(132, 9.5, "  TOTAL RECEIVED", border=1, fill=True)
    pdf.cell(50, 9.5, _pdf_safe_text(f"Rs. {paid:,}  "), border=1, align="R", fill=True, ln=1)

    if due > 0:
        pdf.set_fill_color(254, 242, 242)
        pdf.set_text_color(185, 28, 28)
    else:
        pdf.set_fill_color(236, 253, 245)
        pdf.set_text_color(4, 120, 87)
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.cell(132, 10, "  REMAINING BALANCE DUE", border=1, fill=True)
    pdf.cell(50, 10, _pdf_safe_text(f"Rs. {due:,}  "), border=1, align="R", fill=True, ln=1)

    pdf.ln(22)
    y_sig = pdf.get_y()
    pdf.set_draw_color(150, 155, 165)
    pdf.line(14, y_sig, 75, y_sig)
    pdf.line(130, y_sig, 196, y_sig)

    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(90, 95, 105)
    pdf.cell(91, 5, "Client Signature", align="L")
    pdf.cell(91, 5, _pdf_safe_text(f"Authorized Signatory - {company_cfg['CompanyName']}"), align="R", ln=1)

    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 125, 135)
    pdf.cell(182, 5, "Thank you for trusting Sarangi Media House with your memories.", align="C")

    return bytes(pdf.output())

# ==========================================
# STUDIOQUOTE PRO HELPERS (CALCULATION + PDF)
# ==========================================
def sq_format_deliverables(pkg):
    """Returns a clean list of 'Item (xQty)' strings for a package."""
    items = []
    d_map = pkg.get("deliverables", {})
    if isinstance(d_map, dict):
        for label, default_chk, default_qty, _ in BOOKING_DELIV_CATALOG:
            entry = d_map.get(label)
            if isinstance(entry, dict) and entry.get("enabled"):
                qty = int(entry.get("qty", 1) or 1)
                items.append(f"{label} (x{qty})")
    extra_name = str(pkg.get("extra_deliv_name", "") or "").strip()
    if extra_name:
        extra_qty = int(pkg.get("extra_deliv_qty", 1) or 1)
        items.append(f"{extra_name} (x{extra_qty})")
    return items

def sq_calc_package(pkg, adv_pct):
    all_slots = []
    for d in pkg.get("days", []):
        all_slots.extend(d.get("slots", []))
    items_sum = sum((float(s.get("qty", 1) or 0) * float(s.get("rate", 0) or 0)) for s in all_slots)
    base_sub = float(pkg.get("fixedPrice", 0) or 0) if pkg.get("pricingMode") == "fixed" else items_sum
    discount = min(base_sub, max(0.0, float(pkg.get("discount", 0) or 0)))
    grand_total = max(0.0, base_sub - discount)
    adv_amt = grand_total * (min(100.0, max(0.0, float(adv_pct or 0))) / 100.0)
    bal_amt = max(0.0, grand_total - adv_amt)

    bride_raw, groom_raw = 0.0, 0.0
    for s in all_slots:
        amt = float(s.get("qty", 1) or 0) * float(s.get("rate", 0) or 0)
        stag = s.get("sideTag", pkg.get("side", "both"))
        if stag == "bride":
            bride_raw += amt
        elif stag == "groom":
            groom_raw += amt
        else:
            bride_raw += amt / 2.0
            groom_raw += amt / 2.0
    raw_tot = bride_raw + groom_raw
    ratio = (bride_raw / raw_tot) if raw_tot > 0 else 0.5
    bride_share = round(grand_total * ratio)
    groom_share = round(grand_total - bride_share)
    return {
        "items_sum": items_sum,
        "base_sub": base_sub,
        "discount": discount,
        "grand_total": grand_total,
        "adv_amt": adv_amt,
        "bal_amt": bal_amt,
        "bride_share": bride_share,
        "groom_share": groom_share,
    }

def sq_build_pdf_bytes(quote_obj, company_cfg, pkgs_to_render):
    """Generates a spacious, clean A4 Quotation PDF (PAN only, no VAT, BS-first dates)."""
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()

    pdf.set_fill_color(15, 19, 28)
    pdf.rect(0, 0, 210, 40, style="F")
    pdf.set_fill_color(212, 175, 55)
    pdf.rect(0, 40, 210, 1.5, style="F")

    text_x = 14
    if os.path.exists(LOGO_FILE_PATH):
        try:
            pdf.image(LOGO_FILE_PATH, x=14, y=8.5, h=22)
            text_x = 40
        except Exception:
            text_x = 14

    pdf.set_xy(text_x, 10)
    pdf.set_font("Helvetica", "B", 13.5)
    pdf.set_text_color(212, 175, 55)
    pdf.cell(92, 6.5, _pdf_safe_text(company_cfg["CompanyName"]), ln=1)
    pdf.set_x(text_x)
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(220, 224, 232)
    clean_tel = _clean_phone_text(company_cfg["Phone"])
    pdf.cell(92, 5, _pdf_safe_text(f"{company_cfg['Address']}  |  Tel: {clean_tel}"), ln=1)
    pdf.set_x(text_x)
    pdf.cell(92, 4.5, _pdf_safe_text(f"Reg: {company_cfg['RegNo']}  |  PAN No: {company_cfg['PanVatNo']}"), ln=1)

    cov_side = quote_obj.get("coverageSide", "both")
    cov_lbl = "BRIDE SIDE ONLY" if cov_side == "bride" else ("GROOM SIDE ONLY" if cov_side == "groom" else "BOTH SIDES COVERAGE")
    pdf.set_xy(132, 10)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(64, 6, "WEDDING QUOTATION", align="R", ln=1)
    pdf.set_x(132)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(212, 175, 55)
    pdf.cell(64, 5, _pdf_safe_text(f"{cov_lbl}  |  {quote_obj.get('quoteNumber', '')}"), align="R", ln=1)
    pdf.set_x(132)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(220, 224, 232)
    valid_ad_str = str(quote_obj.get('validUntil', '') or '')
    valid_bs_str = quote_obj.get('validUntilBS') or _ad_to_bs_str(valid_ad_str)
    valid_display = f"{valid_bs_str} BS ({valid_ad_str} AD)" if valid_bs_str else valid_ad_str
    pdf.cell(64, 5, _pdf_safe_text(f"Valid Until: {valid_display}"), align="R", ln=1)

    bride = quote_obj.get("brideName", "").strip()
    groom = quote_obj.get("groomName", "").strip()
    if cov_side == "bride":
        headline = bride or "Bride & Family"
    elif cov_side == "groom":
        headline = groom or "Groom & Family"
    else:
        headline = f"{bride} & {groom}" if (bride and groom) else (bride or groom or "Valued Couple")

    pdf.set_y(48)
    pdf.set_fill_color(248, 249, 251)
    pdf.set_draw_color(220, 223, 230)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(20, 24, 33)
    pdf.cell(182, 7.5, _pdf_safe_text(f"  PREPARED FOR: {headline}"), border="LTR", fill=True, ln=1)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(55, 60, 70)
    c_ph = _clean_phone_text(quote_obj.get("phone", ""))
    pdf.cell(182, 6.5, _pdf_safe_text(f"  Phone: {c_ph or 'N/A'}   |   Venue: {quote_obj.get('venue') or 'TBD'}"), border="LRB", ln=1)
    pdf.ln(6)

    curr = quote_obj.get("currency", "NPR")
    sym = "Rs. " if curr == "NPR" else f"{curr} "
    adv_pct = quote_obj.get("advancePercent", 25)

    for idx, pkg in enumerate(pkgs_to_render):
        fin = sq_calc_package(pkg, adv_pct)
        rec_tag = "  [RECOMMENDED]" if pkg.get("recommended") else ""
        hide_rates = (pkg.get("pricingMode") == "fixed" and pkg.get("hideItemRates"))

        pdf.set_fill_color(15, 19, 28)
        pdf.set_text_color(212, 175, 55)
        pdf.set_font("Helvetica", "B", 10.5)
        pdf.cell(132, 9, _pdf_safe_text(f"  {pkg.get('name', f'Option {idx+1}')}{rec_tag}"), border=1, fill=True)
        pdf.cell(50, 9, _pdf_safe_text(f"{sym}{int(round(fin['grand_total'])):,}  "), border=1, align="R", fill=True, ln=1)

        if pkg.get("subtitle"):
            pdf.set_font("Helvetica", "I", 8.5)
            pdf.set_text_color(80, 85, 95)
            pdf.cell(182, 6, _pdf_safe_text(f"  {pkg.get('subtitle')}"), border="LRB", ln=1)

        pdf.set_fill_color(235, 238, 244)
        pdf.set_text_color(30, 35, 45)
        pdf.set_font("Helvetica", "B", 8.5)
        pdf.cell(48, 7, "  DAY / BS DATE", border="LRB", fill=True)
        pdf.cell(78, 7, "  EVENT / SERVICE", border="LRB", fill=True)
        pdf.cell(16, 7, "QTY", border="LRB", align="C", fill=True)
        pdf.cell(40, 7, "AMOUNT  ", border="LRB", align="R", fill=True, ln=1)

        for d_idx, day in enumerate(pkg.get("days", [])):
            d_label = day.get("label", f"Day {d_idx+1}")
            d_bs = day.get("bs_date", "")
            d_ad = day.get("ad_date") or (_bs_to_ad_str(d_bs) if d_bs else "")
            day_col_txt = f"{d_label}: {d_bs} BS" if d_bs else d_label
            if d_ad:
                day_col_txt += f" ({d_ad})"
            slots = [s for s in day.get("slots", []) if s.get("title") or s.get("rate")]
            if not slots:
                continue
            for s_idx, s in enumerate(slots):
                amt = float(s.get("qty", 1) or 0) * float(s.get("rate", 0) or 0)
                amt_txt = "Included" if hide_rates else f"{sym}{int(round(amt)):,}"
                evt_txt = s.get("title", "Event")
                if cov_side == "both":
                    evt_txt += f" [{str(s.get('sideTag', 'both')).upper()}]"
                if s.get("description"):
                    evt_txt += f" - {s.get('description')}"

                pdf.set_font("Helvetica", "B" if s_idx == 0 else "", 8)
                pdf.set_text_color(30, 35, 45)
                pdf.cell(48, 7.5, _pdf_safe_text(f"  {day_col_txt if s_idx == 0 else ''}"), border="LRB")
                pdf.set_font("Helvetica", "", 8.5)
                pdf.cell(78, 7.5, _pdf_safe_text(f"  {evt_txt[:50]}"), border="LRB")
                pdf.cell(16, 7.5, _pdf_safe_text(f"x{int(s.get('qty', 1))}"), border="LRB", align="C")
                pdf.cell(40, 7.5, _pdf_safe_text(f"{amt_txt}  "), border="LRB", align="R", ln=1)

        deliv_list = sq_format_deliverables(pkg)
        if deliv_list:
            pdf.set_fill_color(248, 249, 251)
            pdf.set_text_color(30, 35, 45)
            pdf.set_font("Helvetica", "B", 8.5)
            pdf.cell(182, 6, "  INCLUDED DELIVERABLES:", border="LR", fill=True, ln=1)
            pdf.set_font("Helvetica", "", 8.5)
            pdf.set_text_color(55, 60, 70)
            pdf.multi_cell(182, 5.5, _pdf_safe_text("  " + ",  ".join(deliv_list)), border="LRB", fill=True)

        summary_rows = [("Subtotal", f"{sym}{int(round(fin['base_sub'])):,}", False)]
        if fin["discount"] > 0:
            summary_rows.append(("Discount", f"-{sym}{int(round(fin['discount'])):,}", False))
        summary_rows.append(("Grand Total", f"{sym}{int(round(fin['grand_total'])):,}", True))
        summary_rows.append((f"Booking Advance ({adv_pct:g}%)", f"{sym}{int(round(fin['adv_amt'])):,}", False))
        summary_rows.append(("Remaining Balance", f"{sym}{int(round(fin['bal_amt'])):,}", False))

        if cov_side == "both" and quote_obj.get("showSideSplit"):
            summary_rows.append(("Bride Side Share", f"{sym}{int(round(fin['bride_share'])):,}", False))
            summary_rows.append(("Groom Side Share", f"{sym}{int(round(fin['groom_share'])):,}", False))

        for lbl, val_str, is_hl in summary_rows:
            pdf.set_x(112)
            if is_hl:
                pdf.set_fill_color(242, 244, 248)
                pdf.set_font("Helvetica", "B", 9)
                pdf.set_text_color(15, 23, 42)
            else:
                pdf.set_fill_color(252, 252, 253)
                pdf.set_font("Helvetica", "", 8.5)
                pdf.set_text_color(55, 60, 70)
            pdf.cell(44, 6.5, _pdf_safe_text(f"  {lbl}"), border="LRB", fill=True)
            pdf.cell(40, 6.5, _pdf_safe_text(f"{val_str}  "), border="LRB", align="R", fill=True, ln=1)

        pdf.ln(6)

    terms_txt = str(quote_obj.get("terms", "") or "").strip()
    if terms_txt:
        pdf.set_font("Helvetica", "B", 8.5)
        pdf.set_text_color(25, 30, 40)
        pdf.cell(182, 5.5, "BOOKING TERMS & NOTES:", ln=1)
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(80, 85, 95)
        pdf.multi_cell(182, 4.5, _pdf_safe_text(terms_txt))

    pdf.ln(14)
    y_sig = pdf.get_y()
    pdf.set_draw_color(150, 155, 165)
    pdf.line(14, y_sig, 75, y_sig)
    pdf.line(130, y_sig, 196, y_sig)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(90, 95, 105)
    pdf.cell(91, 5, "Client Signature", align="L")
    pdf.cell(91, 5, _pdf_safe_text(f"Authorized Signature - {company_cfg['CompanyName']}"), align="R", ln=1)
    return bytes(pdf.output())

def load_sheet_safe(worksheet_name, columns):
    try:
        data = conn.read(worksheet=worksheet_name, ttl=300)
        data = data.dropna(how='all')
        for col in columns:
            if col not in data.columns:
                data[col] = None
        return data[columns], True
    except Exception:
        return pd.DataFrame(columns=columns), False

bookings_df, ok_bookings = load_sheet_safe("Bookings", BOOKING_COLS)
events_df, ok_events = load_sheet_safe("Events", EVENT_COLS)
tx_df, ok_tx = load_sheet_safe("Transactions", TX_COLS)
crew_df, ok_crew = load_sheet_safe("Crew", CREW_COLS)
settings_df, ok_settings = load_sheet_safe("Settings", SETTINGS_COLS)

company_cfg = DEFAULT_SETTINGS.copy()
custom_sahit_records = []
portfolio_items = []
saved_studio_quotes = []

if not settings_df.empty:
    for _, r in settings_df.iterrows():
        k = str(r.get('Key', '')).strip()
        v = str(r.get('Value', '')).strip()
        if k == 'Phone' and v and v.lower() != 'nan':
            cleaned_ph = _clean_phone_text(v)
            if cleaned_ph:
                company_cfg['Phone'] = cleaned_ph
        elif k in company_cfg and v and v.lower() != 'nan':
            company_cfg[k] = v
        elif k == 'SahitCustomJSON' and v and v.lower() != 'nan':
            try:
                loaded_list = json.loads(v)
                if isinstance(loaded_list, list):
                    custom_sahit_records = loaded_list
            except Exception:
                pass
        elif k == 'PortfolioJSON' and v and v.lower() != 'nan':
            try:
                loaded_port = json.loads(v)
                if isinstance(loaded_port, list):
                    portfolio_items = loaded_port
            except Exception:
                pass
        elif k == 'StudioQuoteJSON' and v and v.lower() != 'nan':
            try:
                loaded_sq = json.loads(v)
                if isinstance(loaded_sq, list):
                    saved_studio_quotes = loaded_sq
            except Exception:
                pass

all_sahit_records = []
seen_sahit_keys = set()
for item in (custom_sahit_records + DEFAULT_SAHIT_RECORDS):
    key_tuple = (str(item.get("bs_date", "")).strip(), str(item.get("type", "")).strip())
    if key_tuple[0] and key_tuple[1] and key_tuple not in seen_sahit_keys:
        seen_sahit_keys.add(key_tuple)
        all_sahit_records.append({
            "bs_date": key_tuple[0],
            "type": key_tuple[1],
            "note": str(item.get("note", "")).strip()
        })

sahit_by_bs = {}
for rec in all_sahit_records:
    sahit_by_bs.setdefault(rec["bs_date"], []).append(rec)

def save_settings_state(sahit_list=None, port_list=None, sq_list=None):
    s_list = custom_sahit_records if sahit_list is None else sahit_list
    p_list = portfolio_items if port_list is None else port_list
    q_list = saved_studio_quotes if sq_list is None else sq_list
    rows_to_save = []
    for k, v in company_cfg.items():
        if k == 'Phone':
            clean_p = _clean_phone_text(v)
            rows_to_save.append({'Key': k, 'Value': f"'{clean_p}" if clean_p else ""})
        else:
            rows_to_save.append({'Key': k, 'Value': v})
    rows_to_save.append({'Key': 'SahitCustomJSON', 'Value': json.dumps(s_list)})
    rows_to_save.append({'Key': 'PortfolioJSON', 'Value': json.dumps(p_list)})
    rows_to_save.append({'Key': 'StudioQuoteJSON', 'Value': json.dumps(q_list)})
    new_settings = pd.DataFrame(rows_to_save)
    try:
        conn.update(worksheet="Settings", data=new_settings)
    except Exception:
        conn.create(worksheet="Settings", data=new_settings)
    st.cache_data.clear()

if not bookings_df.empty:
    for col in ['Total', 'Advance', 'Mid Payment', 'Final Payment']:
        bookings_df[col] = pd.to_numeric(bookings_df[col], errors='coerce').fillna(0)
    for d_col, _ in DELIV_FIELDS:
        bookings_df[d_col] = bookings_df[d_col].astype(str).str.lower().isin(['true', '1', 'yes'])
    bookings_df['Paid'] = bookings_df['Advance'] + bookings_df['Mid Payment'] + bookings_df['Final Payment']
    bookings_df['Remaining'] = bookings_df['Total'] - bookings_df['Paid']
    bookings_df['AD_Parsed'] = pd.to_datetime(bookings_df['Primary AD Date'], errors='coerce')
    # Auto-fill missing BS Date from AD Date
    bookings_df['Primary BS Date'] = bookings_df.apply(
        lambda r: str(r['Primary BS Date']).strip() if pd.notna(r['Primary BS Date']) and str(r['Primary BS Date']).strip() not in ["", "nan"] else _ad_to_bs_str(r['Primary AD Date']),
        axis=1
    )

if not events_df.empty:
    events_df['BS Date'] = events_df.apply(
        lambda r: str(r['BS Date']).strip() if pd.notna(r['BS Date']) and str(r['BS Date']).strip() not in ["", "nan"] else _ad_to_bs_str(r['AD Date']),
        axis=1
    )

if not tx_df.empty:
    tx_df['Amount'] = pd.to_numeric(tx_df['Amount'], errors='coerce').fillna(0)
    tx_df['AD_Parsed'] = pd.to_datetime(tx_df['Date'], errors='coerce')
    tx_df['BS Date'] = tx_df.apply(
        lambda r: str(r['BS Date']).strip() if pd.notna(r['BS Date']) and str(r['BS Date']).strip() not in ["", "nan"] else _ad_to_bs_str(r['Date']),
        axis=1
    )

if not crew_df.empty:
    crew_df['Fee'] = pd.to_numeric(crew_df['Fee'], errors='coerce').fillna(0)
    crew_df['Paid Amount'] = pd.to_numeric(crew_df['Paid Amount'], errors='coerce').fillna(0)
    crew_df['Event / Side'] = crew_df['Event / Side'].fillna("All / General").astype(str)
    crew_df['Event Date BS'] = crew_df['Event Date AD'].apply(_ad_to_bs_str)

# ==========================================
# 4. BS-FIRST SYNCHRONIZED BS <-> AD DATE PICKER
# ==========================================
BS_MONTHS = [
    "Baishakh", "Jestha", "Ashadh", "Shrawan",
    "Bhadra", "Ashwin", "Kartik", "Mangsir",
    "Poush", "Magh", "Falgun", "Chaitra"
]

def _valid_bs_days(year, month):
    valid = []
    for d in range(1, 33):
        try:
            nepali_datetime.date(year, month, d)
            valid.append(d)
        except ValueError:
            break
    return valid

def _sync_bs_from_ad(prefix):
    ad_val = st.session_state.get(f"{prefix}_ad")
    if ad_val:
        bs_val = nepali_datetime.date.from_datetime_date(ad_val)
        st.session_state[f"{prefix}_bs_year"] = bs_val.year
        st.session_state[f"{prefix}_bs_month"] = bs_val.month
        st.session_state[f"{prefix}_bs_day"] = bs_val.day

def _sync_ad_from_bs(prefix):
    y = st.session_state[f"{prefix}_bs_year"]
    m = st.session_state[f"{prefix}_bs_month"]
    days = _valid_bs_days(y, m)
    d_key = f"{prefix}_bs_day"
    sel_d = st.session_state.get(d_key, 1)
    if sel_d not in days:
        sel_d = min(sel_d, days[-1])
        st.session_state[d_key] = sel_d
    st.session_state[f"{prefix}_ad"] = nepali_datetime.date(y, m, sel_d).to_datetime_date()

def ad_bs_picker(label, prefix, default_date=None):
    """BS-first date picker with instant automatic two-way BS <-> AD conversion."""
    ad_key = f"{prefix}_ad"
    y_key = f"{prefix}_bs_year"
    m_key = f"{prefix}_bs_month"
    d_key = f"{prefix}_bs_day"

    if ad_key not in st.session_state:
        st.session_state[ad_key] = default_date or date.today()
    if y_key not in st.session_state:
        init_bs = nepali_datetime.date.from_datetime_date(st.session_state[ad_key])
        st.session_state[y_key] = init_bs.year
        st.session_state[m_key] = init_bs.month
        st.session_state[d_key] = init_bs.day

    st.markdown(f"**{label} (BS Primary ↔ AD Auto-Sync)**")
    c1, c2, c3, c4 = st.columns([1, 1.15, 0.8, 1.35])
    with c1:
        st.selectbox("BS Year", list(range(2075, 2095)), key=y_key, on_change=_sync_ad_from_bs, args=(prefix,))
    with c2:
        st.selectbox("BS Month", list(range(1, 13)), format_func=lambda m: BS_MONTHS[m - 1], key=m_key, on_change=_sync_ad_from_bs, args=(prefix,))
    avail_days = _valid_bs_days(st.session_state[y_key], st.session_state[m_key])
    if st.session_state.get(d_key) not in avail_days:
        st.session_state[d_key] = min(st.session_state.get(d_key, 1), avail_days[-1])
    with c3:
        st.selectbox("BS Day", avail_days, key=d_key, on_change=_sync_ad_from_bs, args=(prefix,))
    with c4:
        st.date_input("AD Date (Auto)", key=ad_key, on_change=_sync_bs_from_ad, args=(prefix,))

    f_ad = st.session_state[ad_key]
    f_bs = nepali_datetime.date(st.session_state[y_key], st.session_state[m_key], st.session_state[d_key])
    f_bs_str = str(f_bs)

    sahits_today = sahit_by_bs.get(f_bs_str, [])
    sahit_badge = ""
    if sahits_today:
        types_str = " + ".join([s["type"] for s in sahits_today])
        sahit_badge = f"  |  Sahit: {types_str}"

    booked_today = []
    if not events_df.empty:
        matched_ev = events_df[events_df['BS Date'].astype(str).str.strip() == f_bs_str]
        if not matched_ev.empty:
            booked_today = matched_ev['Client'].astype(str).tolist()

    if booked_today:
        st.caption(f"Selected: **{f_bs_str} BS**  ↔  {f_ad:%Y-%m-%d} AD{sahit_badge}  |  Studio Busy ({len(booked_today)} shoot: {', '.join(booked_today)})")
    else:
        st.caption(f"Selected: **{f_bs_str} BS**  ↔  {f_ad:%Y-%m-%d} AD{sahit_badge}  |  Studio Available")

    return f_ad, f_bs_str

# ==========================================
# 5. FINANCIAL & WALLET CALCULATION ENGINE
# ==========================================
def calculate_wallet_balance(wallet_name):
    bal = 0.0
    if not bookings_df.empty:
        bal += bookings_df[bookings_df['Adv Method'].astype(str).str.strip() == wallet_name]['Advance'].sum()
        bal += bookings_df[bookings_df['Mid Method'].astype(str).str.strip() == wallet_name]['Mid Payment'].sum()
        bal += bookings_df[bookings_df['Final Method'].astype(str).str.strip() == wallet_name]['Final Payment'].sum()

    if not tx_df.empty:
        bal += tx_df[(tx_df['Type'] == 'Income') & (tx_df['Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal -= tx_df[(tx_df['Type'] == 'Expense') & (tx_df['Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal -= tx_df[(tx_df['Type'] == 'Transfer') & (tx_df['Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal += tx_df[(tx_df['Type'] == 'Transfer') & (tx_df['To Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal -= tx_df[(tx_df['Type'] == 'Lend') & (tx_df['Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal += tx_df[(tx_df['Type'] == 'Lend') & (tx_df['Status'] == 'Settled') & (tx_df['To Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal += tx_df[(tx_df['Type'] == 'Borrow') & (tx_df['Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()
        bal -= tx_df[(tx_df['Type'] == 'Borrow') & (tx_df['Status'] == 'Settled') & (tx_df['To Wallet'].astype(str).str.strip() == wallet_name)]['Amount'].sum()

    if not crew_df.empty:
        bal -= crew_df[crew_df['Wallet'].astype(str).str.strip() == wallet_name]['Paid Amount'].sum()

    return int(bal)

# ==========================================
# 6. HEADER & NAVIGATION
# ==========================================
st.markdown(f"""
<div class="brand-header">
    <div>
        <p class="brand-title">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#D4AF37" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/>
                <circle cx="12" cy="13" r="3"/>
            </svg>
            {company_cfg['CompanyName']}
        </p>
        <p class="brand-subtitle">{company_cfg['Address']} &nbsp;•&nbsp; Tel: {company_cfg['Phone']} &nbsp;•&nbsp; Reg: {company_cfg['RegNo']} &nbsp;•&nbsp; PAN No: {company_cfg['PanVatNo']}</p>
    </div>
    <div>
        <span class="badge-gold">STUDIO OS v2.0</span>
    </div>
</div>
""", unsafe_allow_html=True)

NAV_CONFIG = [
    ("dashboard", ":material/dashboard:  Command Dashboard"),
    ("studio_quote", ":material/request_quote:  StudioQuote Pro"),
    ("portfolio", ":material/photo_library:  Portfolio Gallery"),
    ("sahit", ":material/calendar_month:  Sahit Calendar"),
    ("clients", ":material/person_search:  Client Hub"),
    ("new_booking", ":material/add_circle:  New Booking"),
    ("crew", ":material/groups:  Crew & Payouts"),
    ("ledger", ":material/menu_book:  Master Ledger"),
    ("expenses", ":material/account_balance_wallet:  Income, Expenses & Transfers"),
    ("billing", ":material/receipt_long:  Billing & Quotes"),
    ("setup", ":material/settings:  Reset & Setup"),
]

NAV_LABELS = [label for _, label in NAV_CONFIG]
LABEL_TO_KEY = {label: key for key, label in NAV_CONFIG}

if "nav_override" in st.session_state:
    st.session_state["main_nav_widget"] = st.session_state.pop("nav_override")

if is_mobile:
    selected_label = st.selectbox("Navigate Module:", NAV_LABELS, key="main_nav_widget", label_visibility="collapsed")
else:
    with st.sidebar:
        try:
            st.image(LOGO_FILE_PATH, use_container_width=True)
        except Exception:
            pass
        st.caption("NAVIGATION")
        selected_label = st.radio("Navigation", NAV_LABELS, key="main_nav_widget", label_visibility="collapsed")
        st.divider()
        st.caption(f"BS Date: {nepali_datetime.date.today()}\nAD Date: {date.today():%Y-%m-%d}")

active_module = LABEL_TO_KEY[selected_label]

all_ready = ok_bookings and ok_events and ok_tx and ok_crew and ok_settings
if not all_ready and active_module != "setup":
    st.warning("One or more v2 worksheets (`Bookings`, `Events`, `Transactions`, `Crew`, `Settings`) are not initialized yet. Open **Reset & Setup** to initialize your clean v2 database.", icon=":material/warning:")

# ==========================================
# MODULE 1: COMMAND DASHBOARD
# ==========================================
if active_module == "dashboard":
    cash_bal = calculate_wallet_balance("Cash")
    bank_bal = calculate_wallet_balance("Bank")
    esewa_bal = calculate_wallet_balance("eSewa")
    total_liquid = cash_bal + bank_bal + esewa_bal

    total_receivable = int(bookings_df[bookings_df['Remaining'] > 0]['Remaining'].sum()) if not bookings_df.empty else 0
    total_other_income = int(tx_df[tx_df['Type'] == 'Income']['Amount'].sum()) if not tx_df.empty else 0
    total_exp = int(tx_df[tx_df['Type'] == 'Expense']['Amount'].sum()) if not tx_df.empty else 0
    total_crew_paid = int(crew_df['Paid Amount'].sum()) if not crew_df.empty else 0
    total_crew_unpaid = int((crew_df['Fee'] - crew_df['Paid Amount']).clip(lower=0).sum()) if not crew_df.empty else 0

    st.subheader("Financial Overview")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Available Cash", f"Rs. {total_liquid:,}")
    k2.metric("Pending Client Due", f"Rs. {total_receivable:,}")
    k3.metric("Unpaid Crew Dues", f"Rs. {total_crew_unpaid:,}")
    k4.metric("Total Outflows", f"Rs. {total_exp + total_crew_paid:,}")

    st.markdown("#### Studio Wallets & Other Income")
    w1, w2, w3, w4 = st.columns(4)
    w1.metric("Cash in Hand", f"Rs. {cash_bal:,}")
    w2.metric("Bank Account", f"Rs. {bank_bal:,}")
    w3.metric("eSewa Digital", f"Rs. {esewa_bal:,}")
    w4.metric("Other Income (Sales)", f"Rs. {total_other_income:,}")

    st.divider()
    today = pd.Timestamp('today').normalize()

    if not events_df.empty:
        ev_brief = events_df.copy()
        ev_brief['Parsed'] = pd.to_datetime(ev_brief['AD Date'], errors='coerce')
        next_48h = ev_brief[
            (ev_brief['Parsed'] >= today) &
            (ev_brief['Parsed'] <= today + pd.Timedelta(days=1)) &
            (ev_brief['Event Status'].astype(str).str.lower() != 'cancelled')
        ].sort_values(['Parsed', 'Event Order'])

        if not next_48h.empty:
            st.subheader("Morning Brief — Next 48 Hours")
            for _, br in next_48h.iterrows():
                br_bid = str(br.get('Booking ID', '')).strip()
                br_client = str(br.get('Client', 'Client')).strip()
                br_ev_name = str(br.get('Event Name', 'Shoot')).strip()
                br_venue = str(br.get('Venue') or 'Confirm venue')
                br_time = str(br.get('Report Time') or 'As scheduled')
                br_bs = str(br.get('BS Date') or '')
                br_ad = str(br.get('AD Date') or '')
                day_tag = "TODAY" if br['Parsed'] == today else "TOMORROW"

                br_phone, br_due = "", 0
                if not bookings_df.empty:
                    b_match = bookings_df[bookings_df['Booking ID'].astype(str).str.strip() == br_bid]
                    if not b_match.empty:
                        br_phone = _clean_phone_text(b_match.iloc[0].get('Phone', ''))
                        br_due = int(max(b_match.iloc[0].get('Remaining', 0), 0))

                crew_names = []
                if not crew_df.empty:
                    c_match = crew_df[crew_df['Booking ID'].astype(str).str.strip() == br_bid]
                    for _, cr in c_match.iterrows():
                        crew_names.append(f"{cr['Member Name']} ({cr['Role']})")
                crew_txt = ", ".join(crew_names) if crew_names else "Crew TBD"
                wa_digits = _clean_wa_phone(br_phone)
                wa_html = f'<a href="https://wa.me/{wa_digits}" target="_blank" class="wa-btn">WhatsApp Client</a>' if wa_digits else ""
                due_txt = f"Rs. {br_due:,} due on site" if br_due > 0 else "Fully Paid"

                st.markdown(f"""
                <div class="brief-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                        <p class="brief-title">[{day_tag}] {br_client} — {br_ev_name} ({br_bs} BS / {br_ad} AD)</p>
                        {wa_html}
                    </div>
                    <p class="brief-meta">
                        <strong>Call Time:</strong> {br_time} &nbsp;|&nbsp;
                        <strong>Venue:</strong> {br_venue} &nbsp;|&nbsp;
                        <strong>Client Phone:</strong> {br_phone or 'N/A'}<br>
                        <strong>Assigned Crew:</strong> {crew_txt} &nbsp;|&nbsp;
                        <strong>Payment Status:</strong> {due_txt}<br>
                        <strong>Checklist:</strong> Batteries charged • Dual cards formatted • Audio/lights packed
                    </p>
                </div>
                """, unsafe_allow_html=True)
            st.divider()

    month_start = today.replace(day=1)
    monthly_target = max(int(float(company_cfg.get('MonthlyTarget', 300000))), 1)
    month_booked = int(bookings_df[bookings_df['AD_Parsed'] >= month_start]['Total'].sum()) if not bookings_df.empty else 0
    progress_pct = min(month_booked / monthly_target, 1.0)
    st.subheader("Monthly Booking Revenue Target")
    st.progress(progress_pct, text=f"Rs. {month_booked:,} booked this month out of Rs. {monthly_target:,} goal ({int(progress_pct * 100)}%)")

    st.divider()
    col_left, col_right = st.columns([1.35, 1])

    with col_left:
        st.subheader("Upcoming Events")
        if not events_df.empty:
            ev = events_df.copy()
            ev['Parsed'] = pd.to_datetime(ev['AD Date'], errors='coerce')
            upcoming = ev[ev['Parsed'] >= today].sort_values(['Parsed', 'Event Order'])
            if not upcoming.empty:
                st.dataframe(
                    upcoming[['BS Date', 'AD Date', 'Client', 'Event Name', 'Side', 'Venue', 'Event Status']],
                    hide_index=True,
                    use_container_width=True
                )
            else:
                st.info("No upcoming shoots scheduled.", icon=":material/event_available:")
        else:
            st.info("No events recorded yet.", icon=":material/event_note:")

    with col_right:
        st.subheader("Overdue Client Balances")
        if not bookings_df.empty:
            overdue = bookings_df[(bookings_df['AD_Parsed'] <= today) & (bookings_df['Remaining'] > 0)]
            if not overdue.empty:
                st.error(f"{len(overdue)} completed shoot(s) have unpaid balances:", icon=":material/error:")
                st.dataframe(
                    overdue[['Primary BS Date', 'Client', 'Total', 'Remaining']],
                    hide_index=True,
                    use_container_width=True
                )
            else:
                st.success("Zero overdue client balances.", icon=":material/check_circle:")
        else:
            st.info("No bookings yet.", icon=":material/info:")

    if not bookings_df.empty:
        anniv_hits = []
        today_dt = date.today()
        wed_rows = bookings_df[bookings_df['Category'].astype(str).str.lower() == 'wedding']
        for _, wr in wed_rows.iterrows():
            parsed_ad = wr.get('AD_Parsed')
            if pd.isna(parsed_ad):
                continue
            orig_d = parsed_ad.date()
            if orig_d.year >= today_dt.year:
                continue
            try:
                this_yr_anniv = date(today_dt.year, orig_d.month, orig_d.day)
            except ValueError:
                this_yr_anniv = date(today_dt.year, 2, 28)
            days_away = (this_yr_anniv - today_dt).days
            if days_away < 0:
                try:
                    next_yr_anniv = date(today_dt.year + 1, orig_d.month, orig_d.day)
                except ValueError:
                    next_yr_anniv = date(today_dt.year + 1, 2, 28)
                days_away = (next_yr_anniv - today_dt).days
                years_married = (today_dt.year + 1) - orig_d.year
                target_anniv = next_yr_anniv
            else:
                years_married = today_dt.year - orig_d.year
                target_anniv = this_yr_anniv

            if 0 <= days_away <= 14 and years_married >= 1:
                anniv_hits.append({
                    "Client": str(wr.get('Client', '')).strip(),
                    "Phone": _clean_phone_text(wr.get('Phone', '')),
                    "Anniversary BS": _ad_to_bs_str(target_anniv),
                    "Anniversary AD": target_anniv.strftime("%Y-%m-%d"),
                    "Years": years_married,
                    "Days Away": days_away
                })

        if anniv_hits:
            st.divider()
            st.subheader("Upcoming Anniversaries & Repeat-Client Alerts (Next 14 Days)")
            for ah in sorted(anniv_hits, key=lambda x: x["Days Away"]):
                when_txt = "TODAY" if ah["Days Away"] == 0 else f"in {ah['Days Away']} day(s)"
                greet_msg = (
                    f"Warm Happy {ah['Years']} Year Anniversary to {ah['Client']}! "
                    f"It was an honor capturing your special day with {company_cfg['CompanyName']}. "
                    f"Wishing you both endless happiness—whenever you're ready for a family portrait, "
                    f"maternity, or pasni shoot, we'd love to capture your next chapter!"
                )
                wa_digits = _clean_wa_phone(ah["Phone"])
                wa_encoded = urllib.parse.quote(greet_msg)
                wa_btn = f'<a href="https://wa.me/{wa_digits}?text={wa_encoded}" target="_blank" class="wa-btn">Send Wish on WhatsApp</a>' if wa_digits else ""
                st.markdown(f"""
                <div class="brief-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                        <p class="brief-title">{ah['Client']} — {ah['Years']} Year Anniversary ({ah['Anniversary BS']} BS / {ah['Anniversary AD']} AD • {when_txt})</p>
                        {wa_btn}
                    </div>
                    <p class="brief-meta">{greet_msg}</p>
                </div>
                """, unsafe_allow_html=True)

    if not bookings_df.empty:
        st.divider()
        ch1, ch2 = st.columns(2)
        with ch1:
            st.subheader("Revenue by Category")
            cat_df = bookings_df.groupby('Category', as_index=False)['Total'].sum()
            fig1 = px.bar(cat_df, x='Category', y='Total', color='Category',
                          color_discrete_sequence=['#D4AF37', '#3B82F6', '#10B981', '#8B5CF6', '#F59E0B'])
            fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#E5E7EB', showlegend=False, height=280)
            st.plotly_chart(fig1, use_container_width=True)
        with ch2:
            st.subheader("Bookings by Lead Source")
            lead_df = bookings_df.groupby('Lead Source', as_index=False)['Booking ID'].count().rename(columns={'Booking ID': 'Bookings'})
            fig2 = px.pie(lead_df, names='Lead Source', values='Bookings', hole=0.45,
                          color_discrete_sequence=['#D4AF37', '#10B981', '#3B82F6', '#F43F5E', '#A855F7'])
            fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_color='#E5E7EB', height=280)
            st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# MODULE 1C: STUDIOQUOTE PRO (BS-FIRST, PAN ONLY, NO VAT)
# ==========================================
elif active_module == "studio_quote":
    st.subheader("StudioQuote Pro — Multi-Day Quotation Builder")
    st.caption("BS dates are primary everywhere with automatic two-way BS ↔ AD sync. Select Bride Side, Groom Side, or Both Sides to adapt every section automatically.")

    def _default_deliv_dict():
        return {
            label: {"enabled": bool(default_chk), "qty": int(default_qty)}
            for label, default_chk, default_qty, _ in BOOKING_DELIV_CATALOG
        }

    if "sq_active" not in st.session_state:
        default_valid_ad = date.today() + timedelta(days=30)
        st.session_state["sq_active"] = {
            "id": str(uuid.uuid4())[:8].upper(),
            "coverageSide": "both",
            "showSideSplit": False,
            "brideName": "",
            "groomName": "",
            "phone": "",
            "venue": "",
            "quoteNumber": f"SMH-2026-{str(len(saved_studio_quotes) + 1).zfill(3)}",
            "validUntil": str(default_valid_ad),
            "validUntilBS": _ad_to_bs_str(default_valid_ad),
            "currency": "NPR",
            "advancePercent": 25,
            "displayMode": "compare",
            "terms": "1. Booking is confirmed upon advance payment.\n2. Balance due prior to final album/video delivery.\n3. Travel/accommodation outside Kathmandu billed separately.",
            "packages": [
                {
                    "id": str(uuid.uuid4())[:6],
                    "name": "Package Option 1",
                    "subtitle": "",
                    "side": "both",
                    "pricingMode": "auto",
                    "fixedPrice": 0,
                    "hideItemRates": False,
                    "recommended": True,
                    "discount": 0,
                    "deliverables": _default_deliv_dict(),
                    "extra_deliv_name": "",
                    "extra_deliv_qty": 1,
                    "days": [
                        {
                            "id": str(uuid.uuid4())[:6],
                            "label": "Day 1",
                            "bs_date": str(nepali_datetime.date.today()),
                            "ad_date": str(date.today()),
                            "slots": [
                                {
                                    "id": str(uuid.uuid4())[:6],
                                    "title": "",
                                    "description": "",
                                    "sideTag": "both",
                                    "qty": 1,
                                    "rate": 0
                                }
                            ]
                        }
                    ]
                }
            ]
        }

    sq = st.session_state["sq_active"]

    with st.expander(f"Saved Quotations in Cloud ({len(saved_studio_quotes)})", icon=":material/cloud_sync:"):
        sq_top1, sq_top2, sq_top3 = st.columns([2, 1, 1])
        if saved_studio_quotes:
            opts = [f"{q.get('quoteNumber', 'Quote')} — {q.get('brideName') or ''} {q.get('groomName') or ''} ({len(q.get('packages', []))} Opt)" for q in saved_studio_quotes]
            sel_sq_lbl = sq_top1.selectbox("Load Saved Quote", opts, key="sq_load_sel")
            sel_sq_idx = opts.index(sel_sq_lbl)
            if sq_top2.button("Load Selected", icon=":material/folder_open:", use_container_width=True):
                st.session_state["sq_active"] = json.loads(json.dumps(saved_studio_quotes[sel_sq_idx]))
                st.rerun()
            if sq_top3.button("Delete Selected", icon=":material/delete:", use_container_width=True):
                del_id = saved_studio_quotes[sel_sq_idx].get("id")
                updated_sqs = [x for x in saved_studio_quotes if x.get("id") != del_id]
                save_settings_state(sq_list=updated_sqs)
                st.success("Deleted quote from cloud.", icon=":material/check_circle:")
                st.rerun()
        else:
            sq_top1.caption("No saved quotes yet.")
        if st.button("Start New Blank Quote", icon=":material/note_add:"):
            del st.session_state["sq_active"]
            st.rerun()

    sq_tab1, sq_tab2, sq_tab3, sq_tab4 = st.tabs([
        ":material/person: 1. Client & Side",
        ":material/layers: 2. Packages & Deliverables",
        ":material/event_note: 3. Multi-Day Events & BS Dates",
        ":material/picture_as_pdf: 4. Export & Save"
    ])

    with sq_tab1:
        c_side_map = {"bride": "Bride Side Only", "groom": "Groom Side Only", "both": "Both Sides (Joint)"}
        cur_side = sq.get("coverageSide", "both")
        new_side = st.radio(
            "Coverage Side",
            ["bride", "groom", "both"],
            index=["bride", "groom", "both"].index(cur_side) if cur_side in ["bride", "groom", "both"] else 2,
            format_func=lambda x: c_side_map[x],
            horizontal=True
        )
        if new_side != cur_side:
            sq["coverageSide"] = new_side
            if new_side in ["bride", "groom"]:
                sq["showSideSplit"] = False
                for p in sq.get("packages", []):
                    p["side"] = new_side
                    for d in p.get("days", []):
                        for s in d.get("slots", []):
                            s["sideTag"] = new_side
            st.rerun()

        if new_side == "both":
            sq["showSideSplit"] = st.checkbox("Show Bride vs. Groom Cost Split on PDF", value=bool(sq.get("showSideSplit", False)))
            s1, s2 = st.columns(2)
            sq["brideName"] = s1.text_input("Bride / Bride Family Name", value=sq.get("brideName", ""), placeholder="e.g. Ananya Sharma")
            sq["groomName"] = s2.text_input("Groom / Groom Family Name", value=sq.get("groomName", ""), placeholder="e.g. Aarav Adhikari")
        elif new_side == "bride":
            sq["groomName"] = ""
            sq["brideName"] = st.text_input("Bride / Bride Family Name *", value=sq.get("brideName", ""), placeholder="e.g. Reema Bk")
        else:
            sq["brideName"] = ""
            sq["groomName"] = st.text_input("Groom / Groom Family Name *", value=sq.get("groomName", ""), placeholder="e.g. Aarav Adhikari")

        s3, s4, s5 = st.columns(3)
        sq["phone"] = s3.text_input("Client Phone / WhatsApp", value=sq.get("phone", ""), placeholder="98XXXXXXXX")
        sq["venue"] = s4.text_input("Venue / City", value=sq.get("venue", ""), placeholder="e.g. Kathmandu")
        sq["quoteNumber"] = s5.text_input("Quote Number", value=sq.get("quoteNumber", "SMH-2026-001"))

        try:
            init_valid = date.fromisoformat(str(sq.get("validUntil", "")))
        except Exception:
            init_valid = date.today() + timedelta(days=30)
        v_ad, v_bs = ad_bs_picker("Quote Valid Until", f"sq_valid_{sq['id']}", default_date=init_valid)
        sq["validUntil"] = str(v_ad)
        sq["validUntilBS"] = v_bs

    with sq_tab2:
        pc_top1, pc_top2 = st.columns([1.5, 1.5])
        sq["currency"] = pc_top1.selectbox("Currency", ["NPR", "INR", "USD", "EUR", "GBP", "AUD"], index=["NPR", "INR", "USD", "EUR", "GBP", "AUD"].index(sq.get("currency", "NPR")))
        sq["advancePercent"] = pc_top2.number_input("Advance (%)", min_value=0.0, max_value=100.0, value=float(sq.get("advancePercent", 25)), step=5.0)

        sq["displayMode"] = st.radio(
            "PDF Display Mode",
            ["compare", "single"],
            index=0 if sq.get("displayMode", "compare") == "compare" else 1,
            format_func=lambda x: f"Compare All Packages ({len(sq['packages'])})" if x == "compare" else "Selected Package Only",
            horizontal=True
        )

        add_p_col, _ = st.columns([1, 3])
        if add_p_col.button("Add Package Option", icon=":material/add_circle:", type="primary"):
            n_num = len(sq["packages"]) + 1
            sq["packages"].append({
                "id": str(uuid.uuid4())[:6],
                "name": f"Package Option {n_num}",
                "subtitle": "",
                "side": sq.get("coverageSide", "both"),
                "pricingMode": "auto",
                "fixedPrice": 0,
                "hideItemRates": False,
                "recommended": False,
                "discount": 0,
                "deliverables": _default_deliv_dict(),
                "extra_deliv_name": "",
                "extra_deliv_qty": 1,
                "days": [{"id": str(uuid.uuid4())[:6], "label": "Day 1", "bs_date": str(nepali_datetime.date.today()), "ad_date": str(date.today()), "slots": [{"id": str(uuid.uuid4())[:6], "title": "", "description": "", "sideTag": sq.get("coverageSide", "both"), "qty": 1, "rate": 0}]}]
            })
            st.rerun()

        st.divider()
        for p_idx, pkg in enumerate(sq["packages"]):
            if "deliverables" not in pkg or not isinstance(pkg.get("deliverables"), dict):
                pkg["deliverables"] = _default_deliv_dict()
            fin = sq_calc_package(pkg, sq["advancePercent"])
            with st.expander(f"Option {p_idx+1}: {pkg.get('name', 'Package')} — {sq['currency']} {int(round(fin['grand_total'])):,}", expanded=(p_idx == 0)):
                if sq["coverageSide"] == "both":
                    r1, r2, r3 = st.columns([2, 1, 1])
                    pkg["name"] = r1.text_input("Package Name", value=pkg.get("name", ""), key=f"sq_pn_{pkg['id']}")
                    pkg["side"] = r2.selectbox("Package Side", ["both", "bride", "groom"], index=["both", "bride", "groom"].index(pkg.get("side", "both")), key=f"sq_ps_{pkg['id']}")
                    pkg["recommended"] = r3.checkbox("Recommended", value=bool(pkg.get("recommended", False)), key=f"sq_pr_{pkg['id']}")
                else:
                    r1, r3 = st.columns([3, 1])
                    pkg["name"] = r1.text_input("Package Name", value=pkg.get("name", ""), key=f"sq_pn_{pkg['id']}")
                    pkg["side"] = sq["coverageSide"]
                    pkg["recommended"] = r3.checkbox("Recommended", value=bool(pkg.get("recommended", False)), key=f"sq_pr_{pkg['id']}")

                pkg["subtitle"] = st.text_input("Subtitle / Highlight", value=pkg.get("subtitle", ""), placeholder="e.g. Full Wedding Coverage", key=f"sq_psub_{pkg['id']}")

                pm1, pm2, pm3 = st.columns([1.2, 1.2, 1.2])
                pkg["pricingMode"] = pm1.selectbox("Pricing Mode", ["auto", "fixed"], index=0 if pkg.get("pricingMode", "auto") == "auto" else 1, format_func=lambda x: "Sum of Items" if x == "auto" else "Fixed Package Price", key=f"sq_pm_{pkg['id']}")
                if pkg["pricingMode"] == "fixed":
                    pkg["fixedPrice"] = pm2.number_input("Fixed Lump-Sum Price", min_value=0.0, value=float(pkg.get("fixedPrice", 0)), step=5000.0, key=f"sq_pfp_{pkg['id']}")
                    pkg["hideItemRates"] = pm3.checkbox("Hide item rates ('Included')", value=bool(pkg.get("hideItemRates", False)), key=f"sq_phr_{pkg['id']}")
                pkg["discount"] = st.number_input(f"Discount ({sq['currency']})", min_value=0.0, value=float(pkg.get("discount", 0)), step=1000.0, key=f"sq_pdisc_{pkg['id']}")

                st.markdown("##### Included Deliverables (What Client Receives)")
                d_col1, d_col2 = st.columns(2)
                for d_i, (item_label, default_chk, default_qty, _) in enumerate(BOOKING_DELIV_CATALOG):
                    cur_entry = pkg["deliverables"].get(item_label, {"enabled": default_chk, "qty": default_qty})
                    with (d_col1 if d_i % 2 == 0 else d_col2):
                        dc1, dc2 = st.columns([2.2, 1])
                        is_on = dc1.checkbox(item_label, value=bool(cur_entry.get("enabled", False)), key=f"sq_del_on_{pkg['id']}_{d_i}")
                        q_val = dc2.number_input(
                            "Qty",
                            min_value=1,
                            max_value=50,
                            value=int(cur_entry.get("qty", 1) or 1),
                            step=1,
                            disabled=not is_on,
                            key=f"sq_del_q_{pkg['id']}_{d_i}",
                            label_visibility="collapsed"
                        )
                        pkg["deliverables"][item_label] = {"enabled": is_on, "qty": int(q_val)}

                ex1, ex2 = st.columns([2.6, 1])
                pkg["extra_deliv_name"] = ex1.text_input(
                    "Extra Custom Deliverable (Optional)",
                    value=pkg.get("extra_deliv_name", ""),
                    placeholder="e.g. Mini Parent Album / Same-Day Edit Reel",
                    key=f"sq_del_exn_{pkg['id']}"
                )
                pkg["extra_deliv_qty"] = ex2.number_input(
                    "Extra Qty",
                    min_value=1,
                    max_value=50,
                    value=int(pkg.get("extra_deliv_qty", 1) or 1),
                    step=1,
                    key=f"sq_del_exq_{pkg['id']}"
                )

                sel_deliv_preview = sq_format_deliverables(pkg)
                st.markdown(
                    f"<div class='deliv-summary-box'><strong>Selected Deliverables:</strong> {', '.join(sel_deliv_preview) if sel_deliv_preview else 'None selected'}</div>",
                    unsafe_allow_html=True
                )

                if len(sq["packages"]) > 1:
                    if st.button("Delete This Package", icon=":material/delete:", key=f"sq_pdel_{pkg['id']}"):
                        sq["packages"].pop(p_idx)
                        st.rerun()

    with sq_tab3:
        pkg_names = [f"Option {i+1}: {p.get('name', 'Package')}" for i, p in enumerate(sq["packages"])]
        sel_pkg_lbl = st.selectbox("Select Package to Edit Days & Slots", pkg_names, key="sq_edit_pkg_sel")
        active_p_idx = pkg_names.index(sel_pkg_lbl)
        active_pkg = sq["packages"][active_p_idx]

        d_btn_c1, _ = st.columns([1.2, 3])
        if d_btn_c1.button("Add Day", icon=":material/add_circle:", type="primary"):
            next_d = len(active_pkg["days"]) + 1
            active_pkg["days"].append({
                "id": str(uuid.uuid4())[:6],
                "label": f"Day {next_d}",
                "bs_date": str(nepali_datetime.date.today()),
                "ad_date": str(date.today()),
                "slots": [{"id": str(uuid.uuid4())[:6], "title": "", "description": "", "sideTag": sq["coverageSide"], "qty": 1, "rate": 0}]
            })
            st.rerun()

        for d_idx, day in enumerate(active_pkg["days"]):
            cur_bs_str = str(day.get("bs_date") or nepali_datetime.date.today())
            cur_ad_str = day.get("ad_date") or _bs_to_ad_str(cur_bs_str)
            with st.expander(f"{day.get('label', f'Day {d_idx+1}')} — {cur_bs_str} BS ({cur_ad_str} AD)", expanded=True):
                dh1, dh2 = st.columns([2, 1])
                day["label"] = dh1.text_input("Day Label", value=day.get("label", f"Day {d_idx+1}"), key=f"sq_dl_{day['id']}")
                if len(active_pkg["days"]) > 1:
                    if dh2.button("Remove Day", icon=":material/delete:", key=f"sq_drem_{day['id']}"):
                        active_pkg["days"].pop(d_idx)
                        st.rerun()

                try:
                    parts = [int(x) for x in cur_bs_str.split("-")]
                    init_ad_for_day = nepali_datetime.date(parts[0], parts[1], parts[2]).to_datetime_date()
                except Exception:
                    init_ad_for_day = date.today()
                picked_ad, picked_bs_str = ad_bs_picker(f"Select Date for {day['label']}", f"sq_day_{day['id']}", default_date=init_ad_for_day)
                day["bs_date"] = picked_bs_str
                day["ad_date"] = str(picked_ad)

                for s_idx, slot in enumerate(day["slots"]):
                    st.markdown(f"**Slot {s_idx+1}**")
                    if sq["coverageSide"] == "both":
                        sl1, sl2, sl3, sl4 = st.columns([2, 1.1, 0.7, 1])
                        slot["title"] = sl1.text_input("Event / Service Title", value=slot.get("title", ""), placeholder="e.g. Haldi / Wedding Day", key=f"sq_st_{slot['id']}")
                        slot["sideTag"] = sl2.selectbox("Side", ["both", "bride", "groom"], index=["both", "bride", "groom"].index(slot.get("sideTag", "both")), key=f"sq_ss_{slot['id']}")
                        slot["qty"] = sl3.number_input("Qty", min_value=1, value=int(slot.get("qty", 1)), step=1, key=f"sq_sq_{slot['id']}")
                        slot["rate"] = sl4.number_input(f"Rate ({sq['currency']})", min_value=0.0, value=float(slot.get("rate", 0)), step=1000.0, key=f"sq_sr_{slot['id']}")
                    else:
                        sl1, sl3, sl4 = st.columns([2.6, 0.8, 1.2])
                        slot["title"] = sl1.text_input("Event / Service Title", value=slot.get("title", ""), placeholder="e.g. Haldi / Wedding Day", key=f"sq_st_{slot['id']}")
                        slot["sideTag"] = sq["coverageSide"]
                        slot["qty"] = sl3.number_input("Qty", min_value=1, value=int(slot.get("qty", 1)), step=1, key=f"sq_sq_{slot['id']}")
                        slot["rate"] = sl4.number_input(f"Rate ({sq['currency']})", min_value=0.0, value=float(slot.get("rate", 0)), step=1000.0, key=f"sq_sr_{slot['id']}")

                    sl5, sl6 = st.columns([3.6, 0.6])
                    slot["description"] = sl5.text_input("Description / Notes", value=slot.get("description", ""), placeholder="Optional deliverables / crew notes", key=f"sq_sd_{slot['id']}")
                    if len(day["slots"]) > 1:
                        if sl6.button("X", key=f"sq_sdel_{slot['id']}", help="Delete slot"):
                            day["slots"].pop(s_idx)
                            st.rerun()

                if st.button(f"Add Slot to {day.get('label', f'Day {d_idx+1}')}", icon=":material/add:", key=f"sq_sadd_{day['id']}"):
                    day["slots"].append({"id": str(uuid.uuid4())[:6], "title": "", "description": "", "sideTag": sq["coverageSide"], "qty": 1, "rate": 0})
                    st.rerun()

    with sq_tab4:
        sq["terms"] = st.text_area("Booking Terms & Notes", value=sq.get("terms", ""), height=110)

        pkgs_out = sq["packages"] if sq.get("displayMode", "compare") == "compare" else [sq["packages"][0]]
        exp_c1, exp_c2 = st.columns(2)
        with exp_c1:
            if st.button("Save Quote to Google Sheets", icon=":material/cloud_upload:", type="primary", use_container_width=True):
                updated_list = [x for x in saved_studio_quotes if x.get("id") != sq.get("id")]
                updated_list.insert(0, json.loads(json.dumps(sq)))
                save_settings_state(sq_list=updated_list)
                st.success(f"Saved {sq.get('quoteNumber')} to Google Sheets!", icon=":material/check_circle:")
                st.rerun()

        with exp_c2:
            sq_pdf_bytes = sq_build_pdf_bytes(sq, company_cfg, pkgs_out)
            safe_qref = re.sub(r"[^A-Za-z0-9_-]+", "_", sq.get("quoteNumber", "Quote"))
            st.download_button(
                "Download Quotation PDF",
                icon=":material/picture_as_pdf:",
                data=sq_pdf_bytes,
                file_name=f"Quotation_{safe_qref}.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True
            )

        sym = "Rs. " if sq["currency"] == "NPR" else f"{sq['currency']} "
        cov_txt = "Bride Side Only" if sq["coverageSide"] == "bride" else ("Groom Side Only" if sq["coverageSide"] == "groom" else "Both Sides Coverage")
        c_title = sq.get("brideName") if sq["coverageSide"] == "bride" else (sq.get("groomName") if sq["coverageSide"] == "groom" else f"{sq.get('brideName') or ''} & {sq.get('groomName') or ''}".strip(" &"))
        valid_bs_wa = sq.get("validUntilBS") or _ad_to_bs_str(sq.get("validUntil", ""))
        wa_lines = [
            f"*{company_cfg['CompanyName']} — WEDDING QUOTATION ({cov_txt})*",
            f"Ref: {sq.get('quoteNumber')} | Valid Until: {valid_bs_wa} BS ({sq.get('validUntil')} AD)",
            f"Client: {c_title or 'Valued Client'}",
        ]
        if sq.get("venue"):
            wa_lines.append(f"Venue: {sq.get('venue')}")
        wa_lines.append("")
        for i, p in enumerate(pkgs_out):
            fin = sq_calc_package(p, sq["advancePercent"])
            wa_lines.append(f"*{i+1}. {p.get('name')}*{' (Recommended)' if p.get('recommended') else ''}")
            for d in p.get("days", []):
                d_ad_wa = d.get("ad_date") or _bs_to_ad_str(d.get("bs_date", ""))
                d_str = f"{d.get('label')} ({d.get('bs_date')} BS / {d_ad_wa} AD)" if d.get("bs_date") else d.get("label")
                for s in d.get("slots", []):
                    if s.get("title"):
                        wa_lines.append(f"• {d_str}: {s.get('title')} x{s.get('qty', 1)}")
            d_list = sq_format_deliverables(p)
            if d_list:
                wa_lines.append(f"Included Deliverables: {', '.join(d_list)}")
            wa_lines.append(f"*Total: {sym}{int(round(fin['grand_total'])):,}* (Advance {sq['advancePercent']:g}%: {sym}{int(round(fin['adv_amt'])):,})")
            wa_lines.append("")
        wa_lines.append(f"Contact: {company_cfg['Phone']}")
        st.text_area("Copy WhatsApp Quotation Summary", value="\n".join(wa_lines), height=260)

# ==========================================
# MODULE 1A: CLIENT PORTFOLIO GALLERY
# ==========================================
elif active_module == "portfolio":
    st.subheader("Studio Portfolio Gallery (Photo & Video Showcase)")
    st.caption("Present curated wedding films, teasers, and photo collections to clients during consultations or copy links to share via WhatsApp.")

    with st.expander("Add Photo or Video to Portfolio", expanded=(len(portfolio_items) == 0), icon=":material/add_photo_alternate:"):
        st.caption("Paste a **YouTube** link, **Vimeo** link, direct **Image/MP4** URL, or a **Google Drive** share link (set Drive access to *Anyone with the link*).")
        with st.form("add_portfolio_form", clear_on_submit=True):
            p1, p2, p3 = st.columns([1.8, 1, 1.2])
            p_title = p1.text_input("Project / Couple Title *", placeholder="e.g. Aarav & Sita — Gokarna Royal Wedding")
            p_media_type = p2.selectbox("Media Type", ["Photo", "Video"])
            p_category = p3.selectbox("Category", ["Wedding", "Pre-Wedding", "Commercial", "Event", "Portrait", "Music Video"])
            p_url = st.text_input("Photo or Video Link (YouTube, Google Drive, or Direct URL) *", placeholder="https://youtu.be/... or https://drive.google.com/file/d/...")
            p_caption = st.text_input("Short Description / Gear / Venue Note (Optional)", placeholder="e.g. Shot on Sony A7IV • 4K Cinematic Highlight & Full Coverage")

            if st.form_submit_button("Add to Client Portfolio", icon=":material/save:", type="primary", use_container_width=True):
                if not p_title.strip() or not p_url.strip():
                    st.error("Please enter both a Title and a Photo/Video Link.", icon=":material/error:")
                else:
                    new_entry = {
                        "id": str(uuid.uuid4())[:8].upper(),
                        "title": p_title.strip(),
                        "media_type": p_media_type,
                        "category": p_category,
                        "url": p_url.strip(),
                        "caption": p_caption.strip()
                    }
                    updated_portfolio = [new_entry] + list(portfolio_items)
                    save_settings_state(port_list=updated_portfolio)
                    st.success(f"Added **{p_title.strip()}** to your Portfolio Gallery!", icon=":material/check_circle:")
                    st.rerun()

    if not portfolio_items:
        st.info("Your Portfolio Gallery is empty. Add your best YouTube wedding teasers, Google Drive photo links, or commercial films above to showcase them to clients.", icon=":material/photo_library:")
    else:
        f_col1, f_col2, f_col3 = st.columns([1.4, 1.2, 1.2])
        all_cats = ["All Categories", "Wedding", "Pre-Wedding", "Commercial", "Event", "Portrait", "Music Video"]
        sel_cat = f_col1.selectbox("Filter by Category", all_cats)
        sel_media = f_col2.radio("Media Type", ["All", "Photos", "Videos"], horizontal=True)
        with f_col3:
            st.markdown("<div style='height:26px;'></div>", unsafe_allow_html=True)
            if st.button("Book Client for This Category", icon=":material/add_circle:", type="primary", use_container_width=True):
                if sel_cat != "All Categories":
                    st.session_state["prefill_category"] = sel_cat
                st.session_state["nav_override"] = ":material/add_circle:  New Booking"
                st.rerun()

        filtered_port = list(portfolio_items)
        if sel_cat != "All Categories":
            filtered_port = [x for x in filtered_port if x.get("category") == sel_cat]
        if sel_media == "Photos":
            filtered_port = [x for x in filtered_port if x.get("media_type") == "Photo"]
        elif sel_media == "Videos":
            filtered_port = [x for x in filtered_port if x.get("media_type") == "Video"]

        st.divider()
        if not filtered_port:
            st.warning("No portfolio items match the selected filter.", icon=":material/filter_list_off:")
        else:
            photos_list = [x for x in filtered_port if x.get("media_type") == "Photo"]
            videos_list = [x for x in filtered_port if x.get("media_type") == "Video"]

            if videos_list:
                st.markdown("#### Featured Films & Teasers")
                v_cols = st.columns(2)
                for idx, item in enumerate(videos_list):
                    with v_cols[idx % 2]:
                        st.markdown(f"""
                        <div class="portfolio-card">
                            <span class="portfolio-cat-pill">{item.get('category', 'Film')} • VIDEO</span>
                            <p class="portfolio-title">{item.get('title', 'Untitled Film')}</p>
                            <p class="portfolio-caption">{item.get('caption') or company_cfg['CompanyName']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        play_url = _normalize_media_url(item.get("url", ""), "Video")
                        try:
                            st.video(play_url)
                        except Exception:
                            st.markdown(f"[Open Video Link]({item.get('url', '')})")

            if videos_list and photos_list:
                st.divider()

            if photos_list:
                st.markdown("#### Photography Showcase")
                p_cols = st.columns(3)
                for idx, item in enumerate(photos_list):
                    with p_cols[idx % 3]:
                        img_url = _normalize_media_url(item.get("url", ""), "Photo")
                        try:
                            st.image(img_url, use_container_width=True)
                        except Exception:
                            st.warning("Unable to load image preview—verify public link access.", icon=":material/broken_image:")
                        st.markdown(f"""
                        <div class="portfolio-card">
                            <span class="portfolio-cat-pill">{item.get('category', 'Photo')} • PHOTO</span>
                            <p class="portfolio-title">{item.get('title', 'Untitled Photo')}</p>
                            <p class="portfolio-caption">{item.get('caption') or company_cfg['CompanyName']}</p>
                        </div>
                        """, unsafe_allow_html=True)

            st.divider()
            sh_col1, sh_col2 = st.columns([1.4, 1])
            with sh_col1:
                st.markdown("#### Share Portfolio Links with Client (WhatsApp)")
                share_lines = [f"*{company_cfg['CompanyName']} — Sample Portfolio*"]
                for item in filtered_port[:10]:
                    share_lines.append(f"• [{item.get('category')}] {item.get('title')}: {item.get('url')}")
                st.text_area("Copy & Send to Prospective Client", value="\n".join(share_lines), height=160)

            with sh_col2:
                st.markdown("#### Remove a Portfolio Item")
                del_options = [f"{x.get('title')} ({x.get('media_type')} • {x.get('category')}) [ID: {x.get('id')}]" for x in portfolio_items]
                sel_del_item = st.selectbox("Select Item to Remove", del_options)
                if st.button("Delete Selected Item", icon=":material/delete:", type="secondary", use_container_width=True):
                    del_idx = del_options.index(sel_del_item)
                    del_id = portfolio_items[del_idx].get("id")
                    updated_portfolio = [x for x in portfolio_items if x.get("id") != del_id]
                    save_settings_state(port_list=updated_portfolio)
                    st.success("Removed item from portfolio.", icon=":material/check_circle:")
                    st.rerun()

# ==========================================
# MODULE 1B: NEPALI SAHIT CALENDAR
# ==========================================
elif active_module == "sahit":
    st.subheader("Nepali Sahit Calendar (Wedding, Bratabandha & Pasni)")
    st.caption("Add your verified Nepal Panchanga Sahit dates for Wedding (Bibaha), Bratabandha, and Pasni to track studio availability and book clients directly.")

    today_bs = nepali_datetime.date.today()
    default_yr_idx = list(range(2082, 2090)).index(today_bs.year) if today_bs.year in range(2082, 2090) else 1

    sc1, sc2, sc3 = st.columns([1, 1.3, 1.7])
    sel_bs_year = sc1.selectbox("BS Year", list(range(2082, 2090)), index=default_yr_idx)
    sel_bs_month = sc2.selectbox("BS Month", list(range(1, 13)), index=today_bs.month - 1, format_func=lambda m: f"{m:02d} — {BS_MONTHS[m - 1]}")
    filter_types = sc3.multiselect(
        "Filter Ceremony Sahit",
        ["Wedding", "Bratabandha", "Pasni"],
        default=["Wedding", "Bratabandha", "Pasni"]
    )

    with st.expander("Add / Bulk Paste Your Panchanga Sahit Dates", expanded=(len(all_sahit_records) == 0), icon=":material/edit_calendar:"):
        add_tab1, add_tab2 = st.tabs([":material/event_available: Single Date Picker", ":material/playlist_add: Bulk Paste Month Dates"])

        with add_tab1:
            with st.form("add_single_sahit_form", clear_on_submit=True):
                s1, s2, s3, s4 = st.columns([1, 1.2, 1, 1.4])
                cs_y = s1.selectbox("BS Year", list(range(2082, 2092)), index=default_yr_idx, key="cs_y")
                cs_m = s2.selectbox("BS Month", list(range(1, 13)), index=sel_bs_month - 1, format_func=lambda m: BS_MONTHS[m - 1], key="cs_m")
                cs_d = s3.selectbox("BS Day", _valid_bs_days(cs_y, cs_m), key="cs_d")
                cs_type = s4.selectbox("Ceremony", ["Wedding", "Bratabandha", "Pasni"], key="cs_t")
                cs_note = st.text_input("Note (Optional)", placeholder="e.g. Subha Bibaha Muhurta")

                if st.form_submit_button("Save Sahit Date", icon=":material/save:", type="primary", use_container_width=True):
                    new_bs_str = f"{cs_y}-{cs_m:02d}-{cs_d:02d}"
                    updated_custom = [item for item in custom_sahit_records if not (item.get("bs_date") == new_bs_str and item.get("type") == cs_type)]
                    updated_custom.append({"bs_date": new_bs_str, "type": cs_type, "note": cs_note.strip() or f"{BS_MONTHS[cs_m - 1]} {cs_type} Sahit"})
                    save_settings_state(sahit_list=updated_custom)
                    st.success(f"Saved {cs_type} Sahit on {new_bs_str} BS!", icon=":material/check_circle:")
                    st.rerun()

        with add_tab2:
            st.caption("Enter day numbers separated by commas for the selected BS Year & Month (e.g., `8, 13, 15, 22, 29`).")
            with st.form("bulk_sahit_form", clear_on_submit=True):
                b1, b2, b3 = st.columns([1, 1.2, 1.2])
                bk_y = b1.selectbox("BS Year", list(range(2082, 2092)), index=default_yr_idx, key="bk_y")
                bk_m = b2.selectbox("BS Month", list(range(1, 13)), index=sel_bs_month - 1, format_func=lambda m: BS_MONTHS[m - 1], key="bk_m")
                bk_type = b3.selectbox("Ceremony", ["Wedding", "Bratabandha", "Pasni"], key="bk_t")
                bk_days_raw = st.text_input("Day Numbers in Month *", placeholder="e.g. 5, 11, 18, 24, 28")

                if st.form_submit_button("Save All Dates for This Month", icon=":material/playlist_add_check:", type="primary", use_container_width=True):
                    valid_m_days = set(_valid_bs_days(bk_y, bk_m))
                    parsed_days = [int(t.strip()) for t in bk_days_raw.replace(";", ",").split(",") if t.strip().isdigit() and int(t.strip()) in valid_m_days]
                    if not parsed_days:
                        st.error("Please enter valid day numbers for that Nepali month (e.g. 5, 12, 19).", icon=":material/error:")
                    else:
                        updated_custom = list(custom_sahit_records)
                        existing_pairs = {(x.get("bs_date"), x.get("type")) for x in updated_custom}
                        added_cnt = 0
                        for d_val in sorted(set(parsed_days)):
                            bs_fmt = f"{bk_y}-{bk_m:02d}-{d_val:02d}"
                            if (bs_fmt, bk_type) not in existing_pairs:
                                updated_custom.append({"bs_date": bs_fmt, "type": bk_type, "note": f"{BS_MONTHS[bk_m - 1]} {bk_type} Sahit"})
                                existing_pairs.add((bs_fmt, bk_type))
                                added_cnt += 1
                        save_settings_state(sahit_list=updated_custom)
                        st.success(f"Added {added_cnt} {bk_type} Sahit date(s) for {BS_MONTHS[bk_m - 1]} {bk_y}!", icon=":material/check_circle:")
                        st.rerun()

    booked_map = {}
    if not events_df.empty:
        for _, er in events_df.iterrows():
            b_str = str(er.get('BS Date', '')).strip()
            if b_str:
                booked_map.setdefault(b_str, []).append(f"{er.get('Client', '')} ({er.get('Event Name', '')})")

    valid_days = _valid_bs_days(sel_bs_year, sel_bs_month)
    month_prefix = f"{sel_bs_year}-{sel_bs_month:02d}-"
    month_sahits = [r for r in all_sahit_records if r["bs_date"].startswith(month_prefix) and r["type"] in filter_types]
    wed_cnt = sum(1 for r in month_sahits if r["type"] == "Wedding")
    brata_cnt = sum(1 for r in month_sahits if r["type"] == "Bratabandha")
    pasni_cnt = sum(1 for r in month_sahits if r["type"] == "Pasni")
    open_sahit_dates = sorted(list({r["bs_date"] for r in month_sahits if r["bs_date"] not in booked_map}))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Wedding Sahit Days", f"{wed_cnt} Days")
    m2.metric("Bratabandha Sahit", f"{brata_cnt} Days")
    m3.metric("Pasni Sahit", f"{pasni_cnt} Days")
    m4.metric("Open Unbooked Sahits", f"{len(open_sahit_dates)} Dates")

    st.divider()
    st.markdown(f"#### {BS_MONTHS[sel_bs_month - 1]} {sel_bs_year} BS — Monthly Sahit & Studio Availability Grid")

    day_names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    h_cols = st.columns(7)
    for idx, d_name in enumerate(day_names):
        h_cols[idx].markdown(f"<div style='text-align:center; color:#D4AF37; font-size:0.78rem; font-weight:700; letter-spacing:0.06em; padding-bottom:6px;'>{d_name.upper()}</div>", unsafe_allow_html=True)

    first_ad_dt = nepali_datetime.date(sel_bs_year, sel_bs_month, 1).to_datetime_date()
    start_offset = (first_ad_dt.weekday() + 1) % 7
    cells = [None] * start_offset + valid_days
    while len(cells) % 7 != 0:
        cells.append(None)

    for row_start in range(0, len(cells), 7):
        week_cols = st.columns(7)
        for col_idx in range(7):
            day_num = cells[row_start + col_idx]
            with week_cols[col_idx]:
                if day_num is None:
                    st.markdown("<div style='min-height:112px; opacity:0.15; border:1px dashed #374151; border-radius:10px; margin-bottom:8px;'></div>", unsafe_allow_html=True)
                else:
                    bs_str = f"{sel_bs_year}-{sel_bs_month:02d}-{day_num:02d}"
                    ad_dt = nepali_datetime.date(sel_bs_year, sel_bs_month, day_num).to_datetime_date()
                    day_sahits = [s for s in sahit_by_bs.get(bs_str, []) if s["type"] in filter_types]
                    day_bookings = booked_map.get(bs_str, [])
                    badges_html = ""
                    for s in day_sahits:
                        if s["type"] == "Wedding":
                            badges_html += "<div><span class='pill-wedding'>Wedding Sahit</span></div>"
                        elif s["type"] == "Bratabandha":
                            badges_html += "<div><span class='pill-bratabandha'>Bratabandha</span></div>"
                        elif s["type"] == "Pasni":
                            badges_html += "<div><span class='pill-pasni'>Pasni Sahit</span></div>"
                    if day_bookings:
                        badges_html += f"<div><span class='pill-booked'>Booked ({len(day_bookings)})</span></div>"
                    active_cls = "sahit-day-card sahit-day-active" if (day_sahits or day_bookings) else "sahit-day-card"
                    st.markdown(f"""
                    <div class="{active_cls}">
                        <div class="sahit-day-header">
                            <span class="sahit-bs-num">{day_num}</span>
                            <span class="sahit-ad-num">{ad_dt.strftime('%b %d')}</span>
                        </div>
                        <div>{badges_html}</div>
                    </div>
                    """, unsafe_allow_html=True)

    st.divider()
    left_sahit, right_sahit = st.columns([1.4, 1])
    with left_sahit:
        st.markdown(f"#### Saved Sahit Dates in {BS_MONTHS[sel_bs_month - 1]} {sel_bs_year} BS")
        if month_sahits:
            rows_display = []
            for r in sorted(month_sahits, key=lambda x: x["bs_date"]):
                parts = [int(p) for p in r["bs_date"].split("-")]
                ad_conv = nepali_datetime.date(parts[0], parts[1], parts[2]).to_datetime_date()
                b_clients = booked_map.get(r["bs_date"], [])
                rows_display.append({"BS Date": r["bs_date"], "AD Date": ad_conv.strftime("%Y-%m-%d (%a)"), "Ceremony": r["type"], "Studio Status": f"Booked ({', '.join(b_clients)})" if b_clients else "Available", "Notes": r.get("note", "")})
            st.dataframe(pd.DataFrame(rows_display), hide_index=True, use_container_width=True)
        else:
            st.info("No Sahit dates added for this month yet. Use **Add / Bulk Paste Your Panchanga Sahit Dates** above.", icon=":material/event_note:")

    with right_sahit:
        st.markdown("#### Quick-Book or Remove a Sahit Date")
        if month_sahits:
            sahit_choices, sahit_lookup = [], {}
            for r in sorted(month_sahits, key=lambda x: x["bs_date"]):
                parts = [int(p) for p in r["bs_date"].split("-")]
                ad_conv = nepali_datetime.date(parts[0], parts[1], parts[2]).to_datetime_date()
                status_tag = "BOOKED" if r["bs_date"] in booked_map else "FREE"
                lbl = f"{r['bs_date']} BS ({ad_conv:%b %d}) — {r['type']} [{status_tag}]"
                if lbl not in sahit_lookup:
                    sahit_choices.append(lbl)
                    sahit_lookup[lbl] = (ad_conv, r["type"], r["bs_date"])
            chosen_sahit = st.selectbox("Select Sahit Entry", sahit_choices)
            target_ad, target_type, target_bs_str = sahit_lookup[chosen_sahit]
            b_col1, b_col2 = st.columns([1.6, 1])
            with b_col1:
                if st.button("Book This Date", icon=":material/add_circle:", type="primary", use_container_width=True):
                    st.session_state["nb_ev_1_ad"] = target_ad
                    bs_obj = nepali_datetime.date.from_datetime_date(target_ad)
                    st.session_state["nb_ev_1_bs_year"] = bs_obj.year
                    st.session_state["nb_ev_1_bs_month"] = bs_obj.month
                    st.session_state["nb_ev_1_bs_day"] = bs_obj.day
                    st.session_state["prefill_category"] = "Wedding" if target_type == "Wedding" else "Event"
                    st.session_state["prefill_event_name"] = "Main Wedding" if target_type == "Wedding" else f"{target_type} Ceremony"
                    st.session_state["nav_override"] = ":material/add_circle:  New Booking"
                    st.rerun()
            with b_col2:
                if st.button("Delete Date", icon=":material/delete:", type="secondary", use_container_width=True):
                    updated_custom = [item for item in custom_sahit_records if not (item.get("bs_date") == target_bs_str and item.get("type") == target_type)]
                    save_settings_state(sahit_list=updated_custom)
                    st.success("Removed Sahit entry.", icon=":material/check_circle:")
                    st.rerun()

# ==========================================
# MODULE 2: DEDICATED CLIENT HUB
# ==========================================
elif active_module == "clients":
    st.subheader("Client Profile Hub")
    st.caption("Select any client to manage all events, payments, crew assignments, deliverables, call sheets, and net profit in one unified view.")

    if bookings_df.empty:
        st.info("No clients booked yet. Create your first client in **New Booking**.", icon=":material/person_add:")
    else:
        search_q = st.text_input("Search Client by Name or Phone", placeholder="Type client name or phone number...")
        filtered_clients = bookings_df.copy()
        if search_q.strip():
            mask = (
                filtered_clients['Client'].astype(str).str.contains(search_q.strip(), case=False, na=False) |
                filtered_clients['Phone'].astype(str).str.contains(search_q.strip(), case=False, na=False)
            )
            filtered_clients = filtered_clients[mask]

        if filtered_clients.empty:
            st.warning("No matching clients found.", icon=":material/search_off:")
        else:
            client_labels = [f"{r['Client']}  |  {r['Category']}  |  {r['Primary BS Date']} BS (ID: {r['Booking ID']})" for _, r in filtered_clients.iterrows()]
            selected_client_label = st.selectbox("Select Client Profile", client_labels)
            sel_idx = client_labels.index(selected_client_label)
            client_row = filtered_clients.iloc[sel_idx]
            b_id = str(client_row['Booking ID']).strip()
            c_name = str(client_row['Client']).strip()
            c_phone = _clean_phone_text(client_row.get('Phone', ''))

            c_events = events_df[events_df['Booking ID'].astype(str).str.strip() == b_id].copy() if not events_df.empty else pd.DataFrame(columns=EVENT_COLS)
            c_crew = crew_df[crew_df['Booking ID'].astype(str).str.strip() == b_id].copy() if not crew_df.empty else pd.DataFrame(columns=CREW_COLS)
            c_exp = tx_df[(tx_df['Booking ID'].astype(str).str.strip() == b_id) & (tx_df['Type'] == 'Expense')].copy() if not tx_df.empty else pd.DataFrame(columns=TX_COLS)

            pkg_total = int(client_row['Total'])
            pkg_paid = int(client_row['Paid'])
            pkg_due = int(client_row['Remaining'])
            crew_total_fee = int(c_crew['Fee'].sum()) if not c_crew.empty else 0
            direct_exp_total = int(c_exp['Amount'].sum()) if not c_exp.empty else 0
            net_profit = pkg_total - (crew_total_fee + direct_exp_total)

            clean_digits = _clean_wa_phone(c_phone)
            wa_link_html = f'<a href="https://wa.me/{clean_digits}" target="_blank" class="wa-btn">Chat on WhatsApp</a>' if clean_digits else ""

            st.markdown(f"""
            <div class="brand-header">
                <div>
                    <p class="brand-title">{c_name}</p>
                    <p class="brand-subtitle">Phone: {c_phone or 'Not Provided'} &nbsp;•&nbsp; Source: {client_row.get('Lead Source', 'Direct')} &nbsp;•&nbsp; {client_row['Category']} &nbsp;•&nbsp; Status: <b>{client_row['Status']}</b></p>
                </div>
                <div>{wa_link_html}</div>
            </div>
            """, unsafe_allow_html=True)

            f1, f2, f3, f4 = st.columns(4)
            f1.metric("Total Package", f"Rs. {pkg_total:,}")
            f2.metric("Total Received", f"Rs. {pkg_paid:,}")
            f3.metric("Remaining Due", f"Rs. {pkg_due:,}")
            f4.metric("Net Profit", f"Rs. {net_profit:,}")

            st.divider()
            ctab1, ctab2, ctab3, ctab4, ctab5 = st.tabs([
                ":material/event: Events & Call Sheet",
                ":material/payments: Installments & Expenses",
                ":material/groups: Assigned Crew",
                ":material/inventory_2: Deliverables Checklist",
                ":material/receipt: Quick Receipt"
            ])

            with ctab1:
                st.markdown("#### Booked Events")
                if not c_events.empty:
                    c_events['Parsed'] = pd.to_datetime(c_events['AD Date'], errors='coerce')
                    c_events = c_events.sort_values(['Parsed', 'Event Order'])
                    st.dataframe(
                        c_events[['BS Date', 'AD Date', 'Event Name', 'Side', 'Venue', 'Report Time', 'Event Status']],
                        hide_index=True,
                        use_container_width=True
                    )

                    with st.expander("Edit or Delete an Event (Name, BS/AD Date, Venue, Time, Status)", icon=":material/edit_calendar:"):
                        edit_ev_options = [
                            f"{r['Event Name']} — {r['BS Date']} BS (ID: {r['Event ID']})"
                            for _, r in c_events.iterrows()
                        ]
                        sel_edit_ev_lbl = st.selectbox("Select Event to Edit", edit_ev_options, key=f"edit_ev_sel_{b_id}")
                        sel_edit_ev_row = c_events.iloc[edit_ev_options.index(sel_edit_ev_lbl)]
                        ev_id_target = str(sel_edit_ev_row['Event ID']).strip()

                        try:
                            init_ev_ad = pd.to_datetime(sel_edit_ev_row['AD Date']).date()
                        except Exception:
                            init_ev_ad = date.today()

                        upd_ev_ad, upd_ev_bs = ad_bs_picker(
                            "Event Date",
                            f"hub_edit_ev_{ev_id_target}",
                            default_date=init_ev_ad
                        )

                        side_opts = ["Combined", "Bride Side", "Groom Side", "Corporate"]
                        cur_side = str(sel_edit_ev_row.get('Side', 'Combined'))
                        side_idx = side_opts.index(cur_side) if cur_side in side_opts else 0

                        status_opts = ["Scheduled", "Completed", "Postponed", "Cancelled"]
                        cur_stat = str(sel_edit_ev_row.get('Event Status', 'Scheduled'))
                        stat_idx = status_opts.index(cur_stat) if cur_stat in status_opts else 0

                        with st.form(f"edit_ev_form_{ev_id_target}"):
                            ec1, ec2 = st.columns(2)
                            upd_ev_name = ec1.text_input("Event Name *", value=str(sel_edit_ev_row.get('Event Name', '')))
                            upd_ev_side = ec2.selectbox("Coverage Side", side_opts, index=side_idx)
                            ec3, ec4, ec5 = st.columns([1.6, 1, 1])
                            upd_ev_venue = ec3.text_input("Venue / Location", value=str(sel_edit_ev_row.get('Venue', '') or ''))
                            upd_ev_time = ec4.text_input("Reporting Time", value=str(sel_edit_ev_row.get('Report Time', '') or '08:00 AM'))
                            upd_ev_status = ec5.selectbox("Event Status", status_opts, index=stat_idx)

                            btn_c1, btn_c2 = st.columns([2, 1])
                            save_ev_clicked = btn_c1.form_submit_button("Save Event Changes", icon=":material/save:", type="primary", use_container_width=True)
                            del_ev_clicked = btn_c2.form_submit_button("Delete Event", icon=":material/delete:", use_container_width=True)

                            if save_ev_clicked and upd_ev_name.strip():
                                upd_e_df = events_df[EVENT_COLS].copy()
                                e_mask = upd_e_df['Event ID'].astype(str).str.strip() == ev_id_target
                                upd_e_df.loc[e_mask, 'Event Name'] = upd_ev_name.strip()
                                upd_e_df.loc[e_mask, 'Side'] = upd_ev_side
                                upd_e_df.loc[e_mask, 'Venue'] = upd_ev_venue.strip()
                                upd_e_df.loc[e_mask, 'Report Time'] = upd_ev_time.strip()
                                upd_e_df.loc[e_mask, 'BS Date'] = upd_ev_bs
                                upd_e_df.loc[e_mask, 'AD Date'] = str(upd_ev_ad)
                                upd_e_df.loc[e_mask, 'Event Status'] = upd_ev_status
                                conn.update(worksheet="Events", data=upd_e_df)
                                st.cache_data.clear()
                                st.success(f"Updated **{upd_ev_name.strip()}**!", icon=":material/check_circle:")
                                st.rerun()

                            if del_ev_clicked:
                                upd_e_df = events_df[EVENT_COLS].copy()
                                upd_e_df = upd_e_df[upd_e_df['Event ID'].astype(str).str.strip() != ev_id_target]
                                conn.update(worksheet="Events", data=upd_e_df)
                                st.cache_data.clear()
                                st.success("Event deleted.", icon=":material/check_circle:")
                                st.rerun()

                    st.markdown("#### WhatsApp Crew Call Sheet (Custom by Event / Side)")
                    cs_c1, cs_c2 = st.columns([1.4, 1.2])
                    ev_options = [f"{r['Event Name']} — {r['Side']} ({r['BS Date']} BS)" for _, r in c_events.iterrows()]
                    sel_ev_label = cs_c1.selectbox("Choose Event for Call Sheet", ev_options, key=f"cs_ev_sel_{b_id}")
                    ev_row = c_events.iloc[ev_options.index(sel_ev_label)]

                    crew_filter_mode = cs_c2.selectbox(
                        "Filter Crew List",
                        ["Selected Event Only", "Bride Side Only", "Groom Side Only", "All Client Crew"],
                        key=f"cs_crew_filter_{b_id}"
                    )

                    custom_note = st.text_input(
                        "Custom Timing / Freelancer Note (Optional)",
                        placeholder="e.g. Reach venue 30 mins early for lighting setup / Drone only during baraat",
                        key=f"cs_custom_note_{b_id}"
                    )

                    filtered_cs_crew = c_crew.copy()
                    if not filtered_cs_crew.empty:
                        es_series = filtered_cs_crew['Event / Side'].fillna("All / General").astype(str)
                        if crew_filter_mode == "Selected Event Only":
                            target_ev_name = str(ev_row['Event Name']).strip().lower()
                            target_ev_side = str(ev_row['Side']).strip().lower()
                            mask_match = (
                                es_series.str.lower().str.contains(re.escape(target_ev_name), na=False) |
                                ((target_ev_side in ["bride side", "groom side"]) & es_series.str.lower().str.contains(target_ev_side, na=False)) |
                                es_series.str.lower().isin(["all / general", "all / both sides", "both sides", ""])
                            )
                            filtered_cs_crew = filtered_cs_crew[mask_match]
                        elif crew_filter_mode == "Bride Side Only":
                            filtered_cs_crew = filtered_cs_crew[es_series.str.lower().str.contains("bride", na=False) | es_series.str.lower().isin(["all / general", "all / both sides"])]
                        elif crew_filter_mode == "Groom Side Only":
                            filtered_cs_crew = filtered_cs_crew[es_series.str.lower().str.contains("groom", na=False) | es_series.str.lower().isin(["all / general", "all / both sides"])]

                    assigned_lines = []
                    if not filtered_cs_crew.empty:
                        for _, cr in filtered_cs_crew.iterrows():
                            tag_str = str(cr.get('Event / Side', '')).strip()
                            suffix = f"  [{tag_str}]" if tag_str and tag_str != "All / General" else ""
                            assigned_lines.append(f"• {cr['Role']}: {cr['Member Name']}{suffix}")
                    crew_block = "\n".join(assigned_lines) if assigned_lines else "• Crew TBD for this event/side"
                    note_block = custom_note.strip() if custom_note.strip() else (client_row.get('Notes') or 'Carry dual formatted cards & charged batteries.')

                    call_sheet = f"""CREW CALL SHEET — {company_cfg['CompanyName']}
---------------------------------
Client: {c_name} ({c_phone or 'N/A'})
Event: {ev_row['Event Name']} ({ev_row['Side']})
Date: {ev_row['BS Date']} BS / {ev_row['AD Date']} AD
Reporting Time: {ev_row.get('Report Time') or 'As scheduled'}
Venue: {ev_row.get('Venue') or 'Confirm with Lead'}
---------------------------------
ASSIGNED TEAM ({crew_filter_mode}):
{crew_block}
---------------------------------
Notes: {note_block}"""
                    st.text_area("Copy & Forward to Crew / Freelancer WhatsApp", value=call_sheet, height=260)
                else:
                    st.info("No sub-events logged for this client yet.", icon=":material/event_note:")

                with st.expander("Add Another Event / Shoot Day", icon=":material/add_circle:"):
                    new_ev_ad, new_ev_bs = ad_bs_picker("Event Date", f"hub_add_ev_{b_id}")
                    with st.form("add_sub_event_form", clear_on_submit=True):
                        ae1, ae2 = st.columns(2)
                        new_ev_name = ae1.text_input("Event Name *", placeholder="e.g. Reception / Post-Wedding")
                        new_ev_side = ae2.selectbox("Coverage Side", ["Combined", "Bride Side", "Groom Side", "Corporate"])
                        ae3, ae4 = st.columns(2)
                        new_ev_venue = ae3.text_input("Venue", placeholder="e.g. Gokarna Forest Resort")
                        new_ev_time = ae4.text_input("Reporting Time", value="08:00 AM")
                        if st.form_submit_button("Add Event to Client", icon=":material/save:", type="primary", use_container_width=True):
                            if new_ev_name.strip():
                                next_ord = len(c_events) + 1
                                add_ev = pd.DataFrame([{
                                    'Event ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': b_id, 'Client': c_name,
                                    'Event Name': new_ev_name.strip(), 'Side': new_ev_side, 'Venue': new_ev_venue.strip(),
                                    'Report Time': new_ev_time.strip(), 'BS Date': new_ev_bs, 'AD Date': str(new_ev_ad),
                                    'Event Order': next_ord, 'Event Status': 'Scheduled'
                                }])
                                clean_e = events_df[EVENT_COLS] if not events_df.empty else pd.DataFrame(columns=EVENT_COLS)
                                conn.update(worksheet="Events", data=pd.concat([clean_e, add_ev], ignore_index=True))
                                st.cache_data.clear()
                                st.success("Added event to client profile!", icon=":material/check_circle:")
                                st.rerun()

            with ctab2:
                st.markdown("#### Record / Update Client Payments")
                with st.form("client_pay_form"):
                    pc1, pc2 = st.columns(2)
                    upd_adv = pc1.number_input("Booking Advance (NPR)", min_value=0, value=int(client_row['Advance']), step=1000)
                    upd_adv_m = pc2.selectbox("Advance Wallet", ["Bank", "Cash", "eSewa"], index=["Bank", "Cash", "eSewa"].index(str(client_row['Adv Method'])) if str(client_row['Adv Method']) in ["Bank", "Cash", "eSewa"] else 0)
                    pc3, pc4 = st.columns(2)
                    upd_mid = pc3.number_input("Mid Payment (NPR)", min_value=0, value=int(client_row['Mid Payment']), step=1000)
                    upd_mid_m = pc4.selectbox("Mid Wallet", ["Bank", "Cash", "eSewa"], index=["Bank", "Cash", "eSewa"].index(str(client_row['Mid Method'])) if str(client_row['Mid Method']) in ["Bank", "Cash", "eSewa"] else 0)
                    pc5, pc6 = st.columns(2)
                    upd_fin = pc5.number_input("Final Payment (NPR)", min_value=0, value=int(client_row['Final Payment']), step=1000)
                    upd_fin_m = pc6.selectbox("Final Wallet", ["Bank", "Cash", "eSewa"], index=["Bank", "Cash", "eSewa"].index(str(client_row['Final Method'])) if str(client_row['Final Method']) in ["Bank", "Cash", "eSewa"] else 0)
                    upd_status = st.selectbox("Overall Booking Status", ["Booked", "Shooting", "Editing", "Completed", "Delivered"], index=["Booked", "Shooting", "Editing", "Completed", "Delivered"].index(str(client_row['Status'])) if str(client_row['Status']) in ["Booked", "Shooting", "Editing", "Completed", "Delivered"] else 0)
                    if st.form_submit_button("Update Client Payments & Status", icon=":material/save:", type="primary", use_container_width=True):
                        upd_b = bookings_df[BOOKING_COLS].copy()
                        idx_mask = upd_b['Booking ID'].astype(str).str.strip() == b_id
                        upd_b.loc[idx_mask, ['Advance', 'Adv Method', 'Mid Payment', 'Mid Method', 'Final Payment', 'Final Method', 'Status']] = [upd_adv, upd_adv_m, upd_mid, upd_mid_m, upd_fin, upd_fin_m, upd_status]
                        conn.update(worksheet="Bookings", data=upd_b)
                        st.cache_data.clear()
                        st.success("Client payment records updated!", icon=":material/check_circle:")
                        st.rerun()

                st.divider()
                st.markdown("#### Direct Client Expenses (Albums, Frames, Travel)")
                if not c_exp.empty:
                    st.dataframe(c_exp[['BS Date', 'Date', 'Title', 'Category', 'Amount', 'Wallet']], hide_index=True, use_container_width=True)
                else:
                    st.caption("No direct print/travel expenses logged for this client yet.")

            with ctab3:
                st.markdown("#### Freelance Crew Assigned to This Client")
                if not c_crew.empty:
                    st.dataframe(
                        c_crew[['Event Date BS', 'Event Date AD', 'Event / Side', 'Member Name', 'Role', 'Fee', 'Paid Amount', 'Wallet', 'Payment Status']],
                        hide_index=True,
                        use_container_width=True
                    )

                    with st.expander("Edit or Delete Assigned Crew (Fix Name, Role, Event / Side, Fee, Payout)", icon=":material/edit:"):
                        edit_cr_options = [
                            f"{r['Member Name']} ({r['Role']}) — {r.get('Event / Side', 'All / General')} | {r.get('Event Date BS', '')} BS [ID: {r['Assignment ID']}]"
                            for _, r in c_crew.iterrows()
                        ]
                        sel_edit_cr_lbl = st.selectbox("Select Assignment to Edit", edit_cr_options, key=f"edit_cr_sel_{b_id}")
                        sel_edit_cr_row = c_crew.iloc[edit_cr_options.index(sel_edit_cr_lbl)]
                        cr_id_target = str(sel_edit_cr_row['Assignment ID']).strip()

                        role_opts = ["Lead Photographer", "Candid Photographer", "Cinematographer", "Drone Pilot", "Video Editor", "Photo Editor", "Assistant"]
                        cur_role = str(sel_edit_cr_row.get('Role', 'Lead Photographer'))
                        role_idx = role_opts.index(cur_role) if cur_role in role_opts else 0

                        ev_dates_avail = c_events['AD Date'].tolist() if not c_events.empty else [str(client_row['Primary AD Date'])]
                        cur_date = str(sel_edit_cr_row.get('Event Date AD', '')).strip()
                        if cur_date and cur_date not in ev_dates_avail:
                            ev_dates_avail.append(cur_date)
                        date_idx = ev_dates_avail.index(cur_date) if cur_date in ev_dates_avail else 0

                        edit_side_opts = []
                        if not c_events.empty:
                            for _, er in c_events.iterrows():
                                edit_side_opts.append(f"{er['Event Name']} — {er['Side']} ({er['BS Date']} BS)")
                        edit_side_opts.extend(["Bride Side Only", "Groom Side Only", "All / Both Sides", "All / General"])
                        cur_es = str(sel_edit_cr_row.get('Event / Side', 'All / General')).strip()
                        if cur_es and cur_es not in edit_side_opts:
                            edit_side_opts.append(cur_es)
                        es_idx = edit_side_opts.index(cur_es) if cur_es in edit_side_opts else 0

                        wallet_opts = ["Cash", "Bank", "eSewa"]
                        cur_wal = str(sel_edit_cr_row.get('Wallet', 'Cash')).strip()
                        wal_idx = wallet_opts.index(cur_wal) if cur_wal in wallet_opts else 0

                        pstat_opts = ["Unpaid", "Partial", "Paid"]
                        cur_ps = str(sel_edit_cr_row.get('Payment Status', 'Unpaid')).strip()
                        ps_idx = pstat_opts.index(cur_ps) if cur_ps in pstat_opts else 0

                        with st.form(f"edit_cr_form_{cr_id_target}"):
                            ec1, ec2, ec3 = st.columns(3)
                            upd_cr_name = ec1.text_input("Freelancer Name *", value=str(sel_edit_cr_row.get('Member Name', '')))
                            upd_cr_role = ec2.selectbox("Role", role_opts, index=role_idx)
                            upd_cr_date = ec3.selectbox(
                                "Shoot Date (BS / AD)",
                                ev_dates_avail,
                                index=date_idx,
                                format_func=lambda d: f"{_ad_to_bs_str(d)} BS ({d} AD)"
                            )

                            upd_cr_es = st.selectbox("Event / Side", edit_side_opts, index=es_idx)

                            ec4, ec5, ec6, ec7 = st.columns(4)
                            upd_cr_fee = ec4.number_input("Agreed Fee (NPR)", min_value=0, value=int(sel_edit_cr_row.get('Fee', 0)), step=500)
                            upd_cr_paid = ec5.number_input("Paid Amount (NPR)", min_value=0, value=int(sel_edit_cr_row.get('Paid Amount', 0)), step=500)
                            upd_cr_wal = ec6.selectbox("Wallet", wallet_opts, index=wal_idx)
                            upd_cr_stat = ec7.selectbox("Payment Status", pstat_opts, index=ps_idx)

                            btn_c1, btn_c2 = st.columns([2, 1])
                            save_cr_clicked = btn_c1.form_submit_button("Save Crew Changes", icon=":material/save:", type="primary", use_container_width=True)
                            del_cr_clicked = btn_c2.form_submit_button("Delete Assignment", icon=":material/delete:", use_container_width=True)

                            if save_cr_clicked and upd_cr_name.strip():
                                upd_c_df = crew_df[CREW_COLS].copy()
                                c_mask = upd_c_df['Assignment ID'].astype(str).str.strip() == cr_id_target
                                upd_c_df.loc[c_mask, 'Member Name'] = upd_cr_name.strip()
                                upd_c_df.loc[c_mask, 'Role'] = upd_cr_role
                                upd_c_df.loc[c_mask, 'Event Date AD'] = str(upd_cr_date)
                                upd_c_df.loc[c_mask, 'Event / Side'] = upd_cr_es
                                upd_c_df.loc[c_mask, 'Fee'] = upd_cr_fee
                                upd_c_df.loc[c_mask, 'Paid Amount'] = upd_cr_paid
                                upd_c_df.loc[c_mask, 'Wallet'] = upd_cr_wal
                                upd_c_df.loc[c_mask, 'Payment Status'] = upd_cr_stat
                                conn.update(worksheet="Crew", data=upd_c_df)
                                st.cache_data.clear()
                                st.success(f"Updated **{upd_cr_name.strip()}** ({upd_cr_role} — {upd_cr_es})!", icon=":material/check_circle:")
                                st.rerun()

                            if del_cr_clicked:
                                upd_c_df = crew_df[CREW_COLS].copy()
                                upd_c_df = upd_c_df[upd_c_df['Assignment ID'].astype(str).str.strip() != cr_id_target]
                                conn.update(worksheet="Crew", data=upd_c_df)
                                st.cache_data.clear()
                                st.success("Crew assignment deleted.", icon=":material/check_circle:")
                                st.rerun()
                else:
                    st.info("No crew assigned to this client yet.", icon=":material/group_add:")

                with st.form("hub_assign_crew", clear_on_submit=True):
                    st.markdown("**Assign Freelancer**")
                    ac1, ac2, ac3 = st.columns(3)
                    cr_name = ac1.text_input("Freelancer Name *")
                    cr_role = ac2.selectbox("Role", ["Lead Photographer", "Candid Photographer", "Cinematographer", "Drone Pilot", "Video Editor", "Photo Editor", "Assistant"])
                    ev_dates_avail = c_events['AD Date'].tolist() if not c_events.empty else [str(client_row['Primary AD Date'])]
                    cr_date = ac3.selectbox(
                        "Shoot Date (BS / AD)",
                        ev_dates_avail,
                        format_func=lambda d: f"{_ad_to_bs_str(d)} BS ({d} AD)"
                    )

                    assign_side_opts = []
                    if not c_events.empty:
                        for _, er in c_events.iterrows():
                            assign_side_opts.append(f"{er['Event Name']} — {er['Side']} ({er['BS Date']} BS)")
                    assign_side_opts.extend(["Bride Side Only", "Groom Side Only", "All / Both Sides"])
                    cr_event_side = st.selectbox("Assign to Event / Side", assign_side_opts)

                    ac4, ac5, ac6 = st.columns(3)
                    cr_fee = ac4.number_input("Agreed Fee (NPR)", min_value=0, step=500)
                    cr_paid = ac5.number_input("Paid Now (NPR)", min_value=0, step=500)
                    cr_wallet = ac6.selectbox("Paid From", ["Cash", "Bank", "eSewa"])
                    if st.form_submit_button("Assign Crew Member", icon=":material/person_add:", type="primary", use_container_width=True):
                        if cr_name.strip():
                            p_stat = "Paid" if cr_paid >= cr_fee and cr_fee > 0 else ("Partial" if cr_paid > 0 else "Unpaid")
                            new_cr = pd.DataFrame([{
                                'Assignment ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': b_id, 'Client': c_name,
                                'Event Date AD': str(cr_date), 'Event / Side': cr_event_side, 'Member Name': cr_name.strip(),
                                'Role': cr_role, 'Fee': cr_fee, 'Paid Amount': cr_paid, 'Wallet': cr_wallet, 'Payment Status': p_stat
                            }])
                            clean_c = crew_df[CREW_COLS] if not crew_df.empty else pd.DataFrame(columns=CREW_COLS)
                            conn.update(worksheet="Crew", data=pd.concat([clean_c, new_cr], ignore_index=True))
                            st.cache_data.clear()
                            st.success(f"Assigned {cr_name.strip()} to **{cr_event_side}**!", icon=":material/check_circle:")
                            st.rerun()

            with ctab4:
                st.markdown("#### Contracted Package & Deliverables")
                if str(client_row.get('Notes', '')).strip() and str(client_row.get('Notes', '')).lower() != 'nan':
                    st.info(f"**Booked Package Items:** {client_row['Notes']}", icon=":material/inventory_2:")
                chk_vals = {}
                d_col1, d_col2 = st.columns(2)
                for idx, (col_key, label_txt) in enumerate(DELIV_FIELDS):
                    chk_vals[col_key] = (d_col1 if idx % 2 == 0 else d_col2).checkbox(label_txt, value=bool(client_row[col_key]), key=f"deliv_{b_id}_{col_key}")
                done_count = sum(1 for v in chk_vals.values() if v)
                st.progress(done_count / len(DELIV_FIELDS), text=f"{done_count} of {len(DELIV_FIELDS)} deliverables completed")
                if st.button("Save Deliverables Checklist", icon=":material/save:", type="primary", use_container_width=True):
                    upd_b = bookings_df[BOOKING_COLS].copy()
                    idx_mask = upd_b['Booking ID'].astype(str).str.strip() == b_id
                    for col_key, val in chk_vals.items():
                        upd_b.loc[idx_mask, col_key] = val
                    if done_count == len(DELIV_FIELDS):
                        upd_b.loc[idx_mask, 'Status'] = 'Delivered'
                    conn.update(worksheet="Bookings", data=upd_b)
                    st.cache_data.clear()
                    st.success("Deliverables checklist saved!", icon=":material/check_circle:")
                    st.rerun()

            with ctab5:
                ev_str = ", ".join([f"{r['Event Name']} ({r['BS Date']} BS / {r['AD Date']} AD)" for _, r in c_events.iterrows()]) if not c_events.empty else client_row['Primary BS Date']
                pkg_notes_str = str(client_row.get('Notes', '') or '').strip()
                notes_line = f"\nDeliverables: {pkg_notes_str}" if pkg_notes_str and pkg_notes_str.lower() != 'nan' else ""
                quick_bill = f"""=================================
{company_cfg['CompanyName']}
PAN No: {company_cfg['PanVatNo']}
=================================
Receipt #: SMH-{b_id}
Date:      {nepali_datetime.date.today()} BS / {date.today()} AD
Client:    {c_name}
Events:    {ev_str}{notes_line}
---------------------------------
Total Package:     Rs. {pkg_total:,}
Advance Paid:      Rs. {int(client_row['Advance']):,} ({client_row['Adv Method']})
Mid Paid:          Rs. {int(client_row['Mid Payment']):,}
Final Paid:        Rs. {int(client_row['Final Payment']):,}
---------------------------------
TOTAL RECEIVED:    Rs. {pkg_paid:,}
REMAINING DUE:     Rs. {pkg_due:,}
=================================
Thank you for trusting Sarangi Media House"""
                st.text_area("Copy Receipt for WhatsApp", value=quick_bill, height=280)

# ==========================================
# MODULE 3: NEW MULTI-DAY BOOKING
# ==========================================
elif active_module == "new_booking":
    st.subheader("Create New Multi-Day Client Booking")

    def auto_calc_advance():
        if "nb_total" in st.session_state:
            st.session_state.nb_adv = int(st.session_state.nb_total * 0.25)

    cat_options = ["Wedding", "Pre-Wedding", "Commercial", "Event", "Portrait", "Music Video"]
    prefill_cat = st.session_state.pop("prefill_category", None)
    default_cat_idx = cat_options.index(prefill_cat) if prefill_cat in cat_options else 0
    prefill_ev_title = st.session_state.pop("prefill_event_name", "Main Wedding")

    c1, c2, c3, c4 = st.columns([2, 1.3, 1, 1])
    client_name = c1.text_input("Client / Couple Name *", placeholder="e.g. Aarav & Sita")
    client_phone = c2.text_input("Client Phone / WhatsApp", placeholder="e.g. 9841000000")
    category = c3.selectbox("Category", cat_options, index=default_cat_idx)
    lead_src = c4.selectbox("Lead Source", ["Instagram", "TikTok", "Referral", "Facebook", "Repeat Client", "Walk-In"])

    m1, m2, m3 = st.columns(3)
    total_amt = m1.number_input("Total Package Amount (NPR)", min_value=0, step=5000, key="nb_total", on_change=auto_calc_advance)
    adv_amt = m2.number_input("Booking Advance (25%)", min_value=0, step=1000, key="nb_adv")
    adv_wallet = m3.selectbox("Advance Wallet", ["Bank", "Cash", "eSewa"])

    st.divider()
    st.markdown("### Client Deliverables & Item Quantities")
    selected_deliv_items = []
    deliv_flags = {k: False for k in ['Deliv Raw', 'Deliv Culled', 'Deliv Edited', 'Deliv Highlight', 'Deliv FullVideo', 'Deliv Album', 'Deliv Frames', 'Deliv USB']}
    grid_col1, grid_col2 = st.columns(2)
    for idx, (item_label, default_chk, default_qty, mapped_col) in enumerate(BOOKING_DELIV_CATALOG):
        with (grid_col1 if idx % 2 == 0 else grid_col2):
            ic1, ic2 = st.columns([2.2, 1])
            is_checked = ic1.checkbox(item_label, value=default_chk, key=f"nb_deliv_chk_{idx}")
            qty_val = ic2.number_input("Qty", min_value=1, max_value=50, value=default_qty, step=1, disabled=not is_checked, key=f"nb_deliv_qty_{idx}", label_visibility="collapsed")
            if is_checked:
                selected_deliv_items.append(f"{item_label} (x{int(qty_val)})")
                if mapped_col in deliv_flags:
                    deliv_flags[mapped_col] = True

    ex_c1, ex_c2, ex_c3 = st.columns([0.8, 2.2, 1])
    custom_chk = ex_c1.checkbox("Extra Item", value=False, key="nb_deliv_custom_chk")
    custom_name = ex_c2.text_input("Custom Deliverable Name", placeholder="e.g. Mini Parent Album", disabled=not custom_chk, key="nb_deliv_custom_name", label_visibility="collapsed")
    custom_qty = ex_c3.number_input("Custom Qty", min_value=1, max_value=50, value=1, step=1, disabled=not custom_chk, key="nb_deliv_custom_qty", label_visibility="collapsed")
    if custom_chk and custom_name.strip():
        selected_deliv_items.append(f"{custom_name.strip()} (x{int(custom_qty)})")

    st.markdown(f"<div class='deliv-summary-box'><strong>Selected Deliverables:</strong> {', '.join(selected_deliv_items) if selected_deliv_items else 'None selected'}</div>", unsafe_allow_html=True)
    extra_notes = st.text_input("Additional Shoot Notes (Optional)", placeholder="e.g. Bride + Groom combined coverage")

    st.divider()
    st.markdown("### Multi-Day Event Schedule")
    num_events = st.number_input("Number of Shoot Events for This Client", min_value=1, max_value=8, value=1)
    event_entries = []
    for i in range(1, int(num_events) + 1):
        with st.expander(f"Event #{i} Details", expanded=(i == 1), icon=":material/event:"):
            ec1, ec2, ec3, ec4 = st.columns([1.5, 1, 1.5, 1])
            ev_name = ec1.text_input(f"Event {i} Name *", value=(prefill_ev_title if i == 1 else ""), placeholder="e.g. Haldi / Mehndi / Reception", key=f"ev_name_{i}")
            ev_side = ec2.selectbox("Coverage Side", ["Combined", "Bride Side", "Groom Side", "Corporate"], key=f"ev_side_{i}")
            ev_venue = ec3.text_input("Venue / Location", placeholder="e.g. Hyatt Regency, Kathmandu", key=f"ev_venue_{i}")
            ev_time = ec4.text_input("Report Time", value="08:00 AM", key=f"ev_time_{i}")
            ev_ad, ev_bs = ad_bs_picker(f"Event {i} Date", f"nb_ev_{i}")
            event_entries.append((ev_name, ev_side, ev_venue, ev_time, ev_ad, ev_bs))

    if st.button("Save Client Booking", icon=":material/save:", type="primary", use_container_width=True):
        if not client_name.strip():
            st.error("Please enter the Client Name.", icon=":material/error:")
        elif any(not e[0].strip() for e in event_entries):
            st.error("Please fill in the Event Name for every event slot.", icon=":material/error:")
        else:
            b_id = str(uuid.uuid4())[:8].upper()
            first_ad, first_bs = event_entries[0][4], event_entries[0][5]
            combined_notes_parts = []
            if selected_deliv_items:
                combined_notes_parts.append("Deliverables: " + ", ".join(selected_deliv_items))
            if extra_notes.strip():
                combined_notes_parts.append(extra_notes.strip())
            new_booking = pd.DataFrame([{
                'Booking ID': b_id, 'Client': client_name.strip(), 'Phone': client_phone.strip(),
                'Lead Source': lead_src, 'Category': category, 'Primary BS Date': first_bs, 'Primary AD Date': str(first_ad),
                'Total': total_amt, 'Advance': adv_amt, 'Adv Method': adv_wallet, 'Mid Payment': 0, 'Mid Method': adv_wallet,
                'Final Payment': 0, 'Final Method': adv_wallet, 'Status': 'Booked', **deliv_flags, 'Notes': " | ".join(combined_notes_parts)
            }])
            new_events = pd.DataFrame([
                {'Event ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': b_id, 'Client': client_name.strip(), 'Event Name': e[0].strip(), 'Side': e[1], 'Venue': e[2].strip(), 'Report Time': e[3].strip(), 'BS Date': e[5], 'AD Date': str(e[4]), 'Event Order': idx, 'Event Status': 'Scheduled'}
                for idx, e in enumerate(event_entries, start=1)
            ])
            clean_b = bookings_df[BOOKING_COLS] if not bookings_df.empty else pd.DataFrame(columns=BOOKING_COLS)
            clean_e = events_df[EVENT_COLS] if not events_df.empty else pd.DataFrame(columns=EVENT_COLS)
            conn.update(worksheet="Bookings", data=pd.concat([clean_b, new_booking], ignore_index=True))
            conn.update(worksheet="Events", data=pd.concat([clean_e, new_events], ignore_index=True))
            st.cache_data.clear()
            st.success(f"Client **{client_name.strip()}** saved!", icon=":material/check_circle:")
            st.rerun()

# ==========================================
# MODULE 4: CREW DIRECTORY & UNPAID PAYOUTS
# ==========================================
elif active_module == "crew":
    st.subheader("Freelance Crew Summary & Pending Payouts")
    if crew_df.empty:
        st.info("No freelance crew assignments yet. Assign crew inside any client's page in **Client Hub**.", icon=":material/groups:")
    else:
        crew_df['Due'] = (crew_df['Fee'] - crew_df['Paid Amount']).clip(lower=0)
        summary = crew_df.groupby('Member Name', as_index=False).agg(Shoots=('Assignment ID', 'count'), Total_Fee=('Fee', 'sum'), Total_Paid=('Paid Amount', 'sum'), Pending_Due=('Due', 'sum'))
        st.markdown("#### Freelancer Balance Sheet")
        st.dataframe(summary, hide_index=True, use_container_width=True)
        st.divider()
        ed_crew = st.data_editor(crew_df[CREW_COLS], use_container_width=True, hide_index=True, disabled=['Assignment ID', 'Booking ID'], column_config={"Wallet": st.column_config.SelectboxColumn(options=["Cash", "Bank", "eSewa"]), "Payment Status": st.column_config.SelectboxColumn(options=["Unpaid", "Partial", "Paid"])})
        if st.button("Save Crew Payout Changes", icon=":material/save:", type="primary"):
            conn.update(worksheet="Crew", data=ed_crew)
            st.cache_data.clear()
            st.success("Crew payouts saved!", icon=":material/check_circle:")
            st.rerun()

# ==========================================
# MODULE 5: MASTER LEDGER
# ==========================================
elif active_module == "ledger":
    st.subheader("Master Studio Ledger")
    t1, t2, t3 = st.tabs([":material/photo_camera: Client Bookings", ":material/event: All Events", ":material/receipt_long: Studio Transactions"])
    with t1:
        if not bookings_df.empty:
            ed_b = st.data_editor(bookings_df[BOOKING_COLS], use_container_width=True, hide_index=True, disabled=['Booking ID'], column_config={"Status": st.column_config.SelectboxColumn(options=["Booked", "Shooting", "Editing", "Completed", "Delivered"]), "Adv Method": st.column_config.SelectboxColumn(options=["Cash", "Bank", "eSewa"]), "Mid Method": st.column_config.SelectboxColumn(options=["Cash", "Bank", "eSewa"]), "Final Method": st.column_config.SelectboxColumn(options=["Cash", "Bank", "eSewa"])})
            if st.button("Save Bookings Ledger", icon=":material/save:", type="primary"):
                conn.update(worksheet="Bookings", data=ed_b)
                st.cache_data.clear()
                st.success("Bookings ledger updated!", icon=":material/check_circle:")
                st.rerun()
    with t2:
        if not events_df.empty:
            ed_e = st.data_editor(events_df[EVENT_COLS], use_container_width=True, hide_index=True, disabled=['Event ID', 'Booking ID'], column_config={"Event Status": st.column_config.SelectboxColumn(options=["Scheduled", "Completed", "Postponed", "Cancelled"])})
            if st.button("Save Events Ledger", icon=":material/save:", type="primary"):
                conn.update(worksheet="Events", data=ed_e)
                st.cache_data.clear()
                st.success("Events ledger updated!", icon=":material/check_circle:")
                st.rerun()
    with t3:
        if not tx_df.empty:
            ed_t = st.data_editor(tx_df[TX_COLS], use_container_width=True, hide_index=True, disabled=['Tx ID'], column_config={"Type": st.column_config.SelectboxColumn(options=["Income", "Expense", "Transfer", "Lend", "Borrow"]), "Status": st.column_config.SelectboxColumn(options=["Completed", "Pending", "Settled"])})
            if st.button("Save Transactions Ledger", icon=":material/save:", type="primary"):
                conn.update(worksheet="Transactions", data=ed_t)
                st.cache_data.clear()
                st.success("Transactions ledger updated!", icon=":material/check_circle:")
                st.rerun()

# ==========================================
# MODULE 6: INCOME, EXPENSES, TRANSFERS & LOANS
# ==========================================
elif active_module == "expenses":
    st.subheader("Record Other Income, Expense, Wallet Transfer or Loan")
    action_type = st.radio("Select Action", ["Other Income (Sales / Misc)", "Studio / Client Expense", "Wallet Transfer", "Lend / Borrow"], horizontal=True)
    tx_ad, tx_bs = ad_bs_picker("Transaction Date", "tx_main")

    if action_type == "Other Income (Sales / Misc)":
        with st.form("inc_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            inc_title = c1.text_input("Income Description *", placeholder="e.g. Sold old 50mm lens / Frame & print sale")
            inc_amt = c2.number_input("Amount Received (NPR) *", min_value=1, step=100)
            c3, c4 = st.columns(2)
            inc_cat = c3.selectbox("Category", ["Gear / Item Sale", "Camera / Gear Rental", "Print / Frame Sale", "Editing Service", "Commission", "Other Income"])
            inc_wallet = c4.selectbox("Received In Wallet", ["Cash", "Bank", "eSewa"])
            if st.form_submit_button("Save Income", icon=":material/add_card:", type="primary", use_container_width=True):
                if inc_title.strip():
                    new_tx = pd.DataFrame([{'Tx ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': '', 'BS Date': tx_bs, 'Date': str(tx_ad), 'Type': 'Income', 'Title': inc_title.strip(), 'Category': inc_cat, 'Amount': inc_amt, 'Wallet': inc_wallet, 'To Wallet': '', 'Status': 'Completed'}])
                    clean_t = tx_df[TX_COLS] if not tx_df.empty else pd.DataFrame(columns=TX_COLS)
                    conn.update(worksheet="Transactions", data=pd.concat([clean_t, new_tx], ignore_index=True))
                    st.cache_data.clear()
                    st.success(f"Income of Rs. {inc_amt:,} added to {inc_wallet}!", icon=":material/check_circle:")
                    st.rerun()

    elif action_type == "Studio / Client Expense":
        with st.form("exp_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            ex_title = c1.text_input("Expense Description *", placeholder="e.g. Karizma Album & Frame Printing")
            ex_amt = c2.number_input("Amount (NPR) *", min_value=1, step=100)
            c3, c4, c5 = st.columns(3)
            ex_cat = c3.selectbox("Category", ["Album & Print", "Gear & Tech", "Travel & Fuel", "Office Rent & Bills", "Marketing", "Meals", "General"])
            ex_wallet = c4.selectbox("Paid From", ["Cash", "Bank", "eSewa"])
            client_opts = ["General Studio"] + (bookings_df['Client'].tolist() if not bookings_df.empty else [])
            linked_client = c5.selectbox("Link to Client (Deducts from Client Profit)", client_opts)
            if st.form_submit_button("Save Expense", icon=":material/save:", type="primary", use_container_width=True):
                if ex_title.strip():
                    linked_id = str(bookings_df[bookings_df['Client'] == linked_client].iloc[0]['Booking ID']).strip() if linked_client != "General Studio" and not bookings_df.empty else ""
                    new_tx = pd.DataFrame([{'Tx ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': linked_id, 'BS Date': tx_bs, 'Date': str(tx_ad), 'Type': 'Expense', 'Title': ex_title.strip(), 'Category': ex_cat, 'Amount': ex_amt, 'Wallet': ex_wallet, 'To Wallet': '', 'Status': 'Completed'}])
                    clean_t = tx_df[TX_COLS] if not tx_df.empty else pd.DataFrame(columns=TX_COLS)
                    conn.update(worksheet="Transactions", data=pd.concat([clean_t, new_tx], ignore_index=True))
                    st.cache_data.clear()
                    st.success("Expense recorded!", icon=":material/check_circle:")
                    st.rerun()

    elif action_type == "Wallet Transfer":
        with st.form("tr_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            tr_from = c1.selectbox("From Wallet", ["Cash", "Bank", "eSewa"])
            tr_to = c2.selectbox("To Wallet", ["Bank", "eSewa", "Cash"])
            tr_amt = c3.number_input("Amount (NPR)", min_value=1, step=500)
            if st.form_submit_button("Transfer Funds", icon=":material/swap_horiz:", type="primary", use_container_width=True):
                if tr_from == tr_to:
                    st.error("Source and destination wallets must be different.", icon=":material/error:")
                else:
                    new_tx = pd.DataFrame([{'Tx ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': '', 'BS Date': tx_bs, 'Date': str(tx_ad), 'Type': 'Transfer', 'Title': f"{tr_from} → {tr_to}", 'Category': 'Transfer', 'Amount': tr_amt, 'Wallet': tr_from, 'To Wallet': tr_to, 'Status': 'Completed'}])
                    clean_t = tx_df[TX_COLS] if not tx_df.empty else pd.DataFrame(columns=TX_COLS)
                    conn.update(worksheet="Transactions", data=pd.concat([clean_t, new_tx], ignore_index=True))
                    st.cache_data.clear()
                    st.success("Transfer completed!", icon=":material/check_circle:")
                    st.rerun()

    else:
        with st.form("ln_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            ln_dir = c1.selectbox("Loan Type", ["Lend (Money Out)", "Borrow (Money In)"])
            ln_person = c2.text_input("Person / Vendor Name *")
            c3, c4 = st.columns(2)
            ln_amt = c3.number_input("Amount (NPR)", min_value=1, step=500)
            ln_wallet = c4.selectbox("Wallet", ["Cash", "Bank", "eSewa"])
            if st.form_submit_button("Save Loan Record", icon=":material/save:", type="primary", use_container_width=True):
                if ln_person.strip():
                    l_type = "Lend" if "Lend" in ln_dir else "Borrow"
                    new_tx = pd.DataFrame([{'Tx ID': str(uuid.uuid4())[:8].upper(), 'Booking ID': '', 'BS Date': tx_bs, 'Date': str(tx_ad), 'Type': l_type, 'Title': ln_person.strip(), 'Category': 'Loan', 'Amount': ln_amt, 'Wallet': ln_wallet, 'To Wallet': ln_wallet, 'Status': 'Pending'}])
                    clean_t = tx_df[TX_COLS] if not tx_df.empty else pd.DataFrame(columns=TX_COLS)
                    conn.update(worksheet="Transactions", data=pd.concat([clean_t, new_tx], ignore_index=True))
                    st.cache_data.clear()
                    st.success("Loan recorded!", icon=":material/check_circle:")
                    st.rerun()

# ==========================================
# MODULE 7: PAYMENT RECEIPTS & DEAL QUOTATIONS (PAN ONLY)
# ==========================================
elif active_module == "billing":
    b_tab1, b_tab2 = st.tabs([":material/receipt_long: Client Payment Receipt", ":material/description: Quick Deal Quotation"])
    with b_tab1:
        if bookings_df.empty:
            st.info("No bookings available to invoice.", icon=":material/info:")
        else:
            sel_client = st.selectbox("Select Client", bookings_df['Client'].tolist())
            row = bookings_df[bookings_df['Client'] == sel_client].iloc[0]
            base_total = int(row['Total'])
            paid = int(row['Paid'])
            due = base_total - paid
            b_events = events_df[events_df['Booking ID'].astype(str).str.strip() == str(row['Booking ID']).strip()] if not events_df.empty else pd.DataFrame()
            ev_list_str = ", ".join([f"{r['Event Name']} ({r['BS Date']} BS / {r['AD Date']} AD)" for _, r in b_events.iterrows()]) if not b_events.empty else row['Primary BS Date']
            pkg_notes_inv = str(row.get('Notes', '') or '').strip()
            deliv_wa_line = f"\nItems:     {pkg_notes_inv}" if pkg_notes_inv and pkg_notes_inv.lower() != 'nan' else ""
            wa_bill = f"""=================================
{company_cfg['CompanyName']}
{company_cfg['Address']} | PAN No: {company_cfg['PanVatNo']}
=================================
Bill #:    SMH-{row['Booking ID']}
Bill Date: {nepali_datetime.date.today()} BS / {date.today()} AD
Client:    {sel_client}
Events:    {ev_list_str}{deliv_wa_line}
---------------------------------
Package Total:      Rs. {base_total:,}
Advance Paid:       Rs. {int(row['Advance']):,} ({row['Adv Method']})
Mid Paid:           Rs. {int(row['Mid Payment']):,}
Final Paid:         Rs. {int(row['Final Payment']):,}
---------------------------------
TOTAL PAID:         Rs. {paid:,}
REMAINING DUE:      Rs. {due:,}
=================================
Thank you for choosing {company_cfg['CompanyName']}"""
            st.text_area("Copy WhatsApp Receipt", value=wa_bill, height=320)
            pdf_bytes = build_invoice_pdf_bytes(company_cfg, row, sel_client, ev_list_str, pkg_notes_inv, base_total, paid, due)
            safe_filename = re.sub(r"[^A-Za-z0-9_-]+", "_", sel_client.strip()) or "Client"
            st.download_button("Download Official Receipt (PDF)", icon=":material/picture_as_pdf:", data=pdf_bytes, file_name=f"Receipt_{safe_filename}_SMH-{row['Booking ID']}.pdf", mime="application/pdf", type="primary")

    with b_tab2:
        qc1, qc2 = st.columns([2, 1])
        q_name = qc1.text_input("Prospective Client Name")
        q_pkg = qc2.selectbox("Coverage Scope", ["Full Wedding (Bride + Groom)", "Single Side Wedding", "Pre-Wedding + Wedding", "Commercial / Brand Film", "Custom Event"])
        qc3, qc4, qc5 = st.columns(3)
        q_tot = qc3.number_input("Quoted Lump-Sum (NPR)", min_value=0, step=5000)
        q_adv_pct = qc4.selectbox("Booking Advance %", [25, 30, 50, 20])
        q_deliv = qc5.text_input("Delivery Timeline", value="3 to 4 Weeks")
        q_inc = st.text_area("Included Crew & Deliverables", value="• Lead Photographer & Cinematographer\n• Drone Coverage on Main Day\n• 1 Karizma Album + 2 Premium Photo Frames + Pen Drive\n• Cinematic Highlight Film + Full Event Video")
        if st.button("Generate Proposal", icon=":material/auto_awesome:", type="primary"):
            adv_calc = int(q_tot * (q_adv_pct / 100))
            prop = f"""=================================
{company_cfg['CompanyName']}
PAN No: {company_cfg['PanVatNo']}
       OFFICIAL QUOTATION
=================================
Date: {nepali_datetime.date.today()} BS / {date.today()} AD
Prepared For: {q_name}
Package: {q_pkg}
---------------------------------
INVESTMENT:
Total Package:    Rs. {q_tot:,}
Booking Advance:  Rs. {adv_calc:,} ({q_adv_pct}%)
---------------------------------
INCLUSIONS:
{q_inc}

Delivery: {q_deliv} after final event
=================================
Valid for 15 days. Confirm via advance to lock dates."""
            st.text_area("Copy Quotation for WhatsApp", value=prop, height=320)

# ==========================================
# MODULE 8: COMPANY SETTINGS & CLEAN-SLATE RESET
# ==========================================
elif active_module == "setup":
    st.subheader("Company Profile & Bill Header Settings")
    with st.form("company_settings_form"):
        sc1, sc2 = st.columns(2)
        s_name = sc1.text_input("Registered Company Name", value=company_cfg['CompanyName'])
        s_addr = sc2.text_input("Office Address", value=company_cfg['Address'])
        sc3, sc4, sc5 = st.columns(3)
        s_reg = sc3.text_input("OCR Registration No.", value=company_cfg['RegNo'])
        s_pan = sc4.text_input("PAN Number", value=company_cfg['PanVatNo'])
        s_phone = sc5.text_input("Official Studio Contact Phone", value=_clean_phone_text(company_cfg['Phone']), help="Saved safely as plain text so Google Sheets will not add a minus sign or revert it.")
        s_goal = st.number_input("Monthly Revenue Target (NPR)", min_value=10000, value=int(float(company_cfg['MonthlyTarget'])), step=25000)

        if st.form_submit_button("Save Company Settings", icon=":material/save:", type="primary", use_container_width=True):
            clean_phone_save = _clean_phone_text(s_phone)
            rows_to_save = [
                {'Key': 'CompanyName', 'Value': s_name.strip()},
                {'Key': 'Address', 'Value': s_addr.strip()},
                {'Key': 'RegNo', 'Value': s_reg.strip()},
                {'Key': 'PanVatNo', 'Value': s_pan.strip()},
                {'Key': 'Phone', 'Value': f"'{clean_phone_save}" if clean_phone_save else ""},
                {'Key': 'MonthlyTarget', 'Value': str(int(s_goal))}
            ]
            if custom_sahit_records:
                rows_to_save.append({'Key': 'SahitCustomJSON', 'Value': json.dumps(custom_sahit_records)})
            if portfolio_items:
                rows_to_save.append({'Key': 'PortfolioJSON', 'Value': json.dumps(portfolio_items)})
            if saved_studio_quotes:
                rows_to_save.append({'Key': 'StudioQuoteJSON', 'Value': json.dumps(saved_studio_quotes)})
            new_settings = pd.DataFrame(rows_to_save)
            try:
                conn.update(worksheet="Settings", data=new_settings)
                st.cache_data.clear()
                st.success("Company details & official phone saved!", icon=":material/check_circle:")
                st.rerun()
            except Exception:
                conn.create(worksheet="Settings", data=new_settings)
                st.cache_data.clear()
                st.success("Settings tab created and saved!", icon=":material/check_circle:")
                st.rerun()

    st.divider()
    st.subheader("Clean-Slate Database Reset & Auto-Initializer")
    st.info("Ensure your Google Sheet has **5 tabs** named exactly: `Bookings`, `Events`, `Transactions`, `Crew`, and `Settings`.", icon=":material/info:")

    confirm_wipe = st.checkbox("I confirm I want to wipe all existing records in Bookings, Events, Transactions, and Crew to start fresh.")
    if st.button("Reset All Data & Initialize Clean v2 Tables", icon=":material/restart_alt:", type="primary", disabled=not confirm_wipe):
        try:
            st.cache_data.clear()
            conn.reset()
            safe_settings_rows = []
            for k, v in company_cfg.items():
                if k == 'Phone':
                    cp = _clean_phone_text(v)
                    safe_settings_rows.append({'Key': k, 'Value': f"'{cp}" if cp else ""})
                else:
                    safe_settings_rows.append({'Key': k, 'Value': v})
            tables = {
                "Bookings": pd.DataFrame(columns=BOOKING_COLS),
                "Events": pd.DataFrame(columns=EVENT_COLS),
                "Transactions": pd.DataFrame(columns=TX_COLS),
                "Crew": pd.DataFrame(columns=CREW_COLS),
                "Settings": pd.DataFrame(safe_settings_rows)
            }
            for sheet_name, df_init in tables.items():
                time.sleep(1.1)
                try:
                    conn.update(worksheet=sheet_name, data=df_init)
                except Exception:
                    conn.create(worksheet=sheet_name, data=df_init)
            st.cache_data.clear()
            st.success("Clean-slate reset complete! All 5 tables are initialized and ready.", icon=":material/check_circle:")
            st.rerun()
        except Exception as e:
            st.error(f"Write failed: {type(e).__name__} — {e}", icon=":material/error:")
