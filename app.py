import streamlit as st
import pandas as pd
import urllib.parse
from fpdf import FPDF

st.set_page_config(page_title="FetoAnalytics", layout="wide", page_icon="📊")

st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
.hero { background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #0EA5E9 100%); border-radius: 20px; padding: 28px 24px; color: white; margin-bottom: 18px; }
.hero h1 { font-size: 38px; margin: 0; letter-spacing: -1px; }
.hero h1 span { color: #38BDF8; }
.hero p { color: #CBD5E1; font-size: 15px; margin: 6px 0 0 0; }
.hero-badge { background: #22C55E; color: white; font-size: 12px; padding: 5px 10px; border-radius: 20px; font-weight: 700; }
.kpi-card { background:#0F172A; border-radius:16px; padding:18px; color:white; margin-bottom:12px; border: 1px solid #1E293B; }
.kpi-label { color:#94A3B8; font-size:14px; }
.kpi-value { color:white; font-size:28px; font-weight:800; }
.kpi-sub { color:#34D399; font-size:12px; }
.stButton>button { border-radius: 12px; font-weight: 700; height: 48px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <span class="hero-badge">● LIVE • NIGERIA</span>
  <h1>Feto<span>Analytics</span></h1>
  <p>Smart Fintech Analytics • Built by OGE FESTUS FESTUS • Find the leak. Fix it. Grow revenue.</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 👀 View Mode")
view_mode = st.sidebar.radio("Who is viewing?", ["👔 Client View", "🎓 Full Portfolio View"], index=0)
st.sidebar.caption("Client View = Dashboard + Demo only.")
st.sidebar.markdown("---")

if view_mode == "👔 Client View":
    page_options = ["🏠 Dashboard", "🎬 Demo for Clients"]
else:
    page_options = ["🏠 Dashboard", "🎬 Demo for Clients", "🧹 1. Data Cleaning Lab", "⭐ 2. Star Schema", "📏 3. Metrics Definitions", "💡 4. Insights & Storytelling", "🔄 5. Pipeline Health", "⚡ 6. Big Data Performance", "✅ 7. Data Quality Tests", "🧪 8. A/B Testing Lab", "📝 9. Stakeholder Request", "🔒 10. Security & Cost"]

page = st.sidebar.selectbox("Go to:", page_options)
st.sidebar.markdown("---")
st.sidebar.markdown("**FetoAnalytics**")
st.sidebar.caption("Built by OGE FESTUS FESTUS")

try:
    df = pd.read_csv("data/warehouse.csv")
    crypto = pd.read_csv("data/crypto.csv")
    trans = pd.read_csv("data/transactions.csv")
    df['date'] = pd.to_datetime(df['date'])
    trans['date'] = pd.to_datetime(trans['date'])
    has_data = True
except:
    has_data = False

def kpi_card(label, value, sub):
    return f'<div class="kpi-card"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>'

def make_pdf(rev, vol, rate, users, worst, wrate, lost):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 22)
    pdf.cell(0, 12, "FetoAnalytics Report", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, "Built by OGE FESTUS FESTUS", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, f"Revenue: N{rev:,.0f}", new_x="LMARGIN", new_y
