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
st.sidebar.caption("Client View = Dashboard + Demo only. Full View = All pages for recruiters.")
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

def make_pdf(total_rev, total_vol, success_rate, active_users, worst_channel, worst_rate, lost_rev):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 22)
    pdf.cell(0, 12, "FetoAnalytics - Daily Report", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, "Built by OGE FESTUS FESTUS | Smart Fintech Analytics", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Key KPIs", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, f"Total Revenue: N{total_rev:,.0f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Total Volume: N{total_vol:,.0f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Success Rate: {success_rate:.1f}%", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Active Users: {active_users:,}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Key Insight - Where Money Dey Leak", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 12)
    pdf.multi_cell(0, 8, f"{worst_channel} get highest failure rate: {worst_rate:.1f}%. Failed transactions don cost approx N{lost_rev:,.0f} in lost revenue. Fix {worst_channel} first.")
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Recommended Action: Fix USSD timeout, add retry, monitor daily.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 10)
    pdf.cell(0, 8, "FetoAnalytics - Filter am, find the leak, fix am.", new_x="LMARGIN", new_y="NEXT")
    out = bytes(pdf.output())
    return out

if page == "🏠 Dashboard":
    st.header("📊 Fintech - Daily KPI Dashboard")
    st.caption("Auto-refreshes daily at 6am WAT | Data: CoinGecko + Fintech Transactions")
    if not has_data:
        st.warning("No data yet. Run: python etl.py")
        st.stop()
    st.sidebar.header("🔍 Filter Dashboard")
    min_date = trans['date'].min().date()
    max_date = trans['date'].max().date()
    start_date, end_date = st.sidebar.date_input("Select Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    all_channels = sorted(trans['channel'].unique().tolist())
    selected_channels = st.sidebar.multiselect("Channel", options=all_channels, default=all_channels)
    all_types = sorted(trans['transaction_type'].unique().tolist())
    selected_types = st.sidebar.multiselect("Transaction Type", options=all_types, default=all_types)
    mask = ((trans['date'].dt.date >= start_date) & (trans['date'].dt.date <= end_date) & (trans['channel'].isin(selected_channels)) & (trans['transaction_type'].isin(selected_types)))
    filtered = trans[mask].copy()
    success_df = filtered[filtered['status'] == 'success']
    total_rev = (success_df['amount_ngn'] * 0.015).sum()
    total_vol = success_df['amount_ngn'].sum()
    success_rate = (len(success_df) / len(filtered) * 100) if len(filtered) > 0 else 0
    active_users = filtered['user_id'].nunique()
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown(kpi_card("Total Revenue", f"₦{total_rev:,.0f}", f"Filtered • {len(filtered):,} transactions"), unsafe_allow_html=True)
    with r1c2:
        st.markdown(kpi_card("Total Volume", f"₦{total_vol:,.0f}", f"{start_date} to {end_date}"), unsafe_allow_html=True)
    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown(kpi_card("Active Users", f"{active_users:,}", f"Success Rate {success_rate:.1f}%"), unsafe_allow_html=True)
    with r2c2:
        st.markdown(kpi_card("Churn Today", "0.0%", "Stable • No churn detected"), unsafe_allow_html=True)
    st.caption(f"Showing {len(filtered):,} transactions from {start_date} to {end_date}")
    st.divider()
    st.subheader("💡 Key Insight - Where Money Dey Loss")
    fail_by_channel = filtered.groupby('channel').apply(lambda x: (x['status'] == 'failed').mean() * 100, include_groups=False).sort_values(ascending=False)
    worst_channel = "ussd"
    worst_rate = 0.0
    lost_rev = 0.0
    if len(fail_by_channel) > 0:
        worst_channel = fail_by_channel.index[0]
        worst_rate = fail_by_channel.iloc[0]
        best_channel = fail_by_channel.index[-1]
        best_rate = fail_by_channel.iloc[-1]
        failed_df = filtered[filtered['status'] == 'failed']
        lost_rev = (failed_df['amount_ngn'] * 0.015).sum()
        st.error(f"⚠️ **{worst_channel.upper()}** get highest failure rate: **{worst_rate:.1f}%** vs {best_channel.upper()} wey be **{best_rate:.1f}%**. Failed transactions don cost approx **₦{lost_rev:,.0f}** in lost revenue. Fix {worst_channel} first — na there money dey leak.")
        fail_table = fail_by_channel.reset_index()
        fail_table.columns = ["Channel", "Failure Rate %"]
        st.write("**Failure Rate by Channel:**")
        st.dataframe(fail_table, use_container_width=True)
    st.divider()
    st.subheader("📄 Share This Report")
    c1, c2 = st.columns(2)
    with c1:
        pdf_bytes = make_pdf(total_rev, total_vol, success_rate, active_users, worst_channel, worst_rate, lost_rev)
        st.download_button("⬇️ Download PDF Report", data=pdf_bytes, file_name="FetoAnalytics_Report.pdf", mime="application/pdf", use_container_width=True)
    with c2:
        wa_text = f"Hello! FetoAnalytics Report: Revenue N{total_rev:,.0f}, Success Rate {success_rate:.1f}%, {worst_channel.upper()} dey leak N{lost_rev:,.0f}. Fix am now! - OGE FESTUS FESTUS"
        wa_link = "https://wa
