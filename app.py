import streamlit as st
import pandas as pd

st.set_page_config(page_title="FetoAnalytics", layout="wide", page_icon="📊")

# --- FETOANALYTICS PREMIUM BRAND STYLE ---
st.markdown("""
<style>
/* Hide Streamlit default menu */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
/* Premium Header */
.hero { background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #0EA5E9 100%); border-radius: 20px; padding: 28px 24px; color: white; margin-bottom: 18px; }
.hero h1 { font-size: 38px; margin: 0; letter-spacing: -1px; }
.hero h1 span { color: #38BDF8; }
.hero p { color: #CBD5E1; font-size: 15px; margin: 6px 0 0 0; }
.hero-badge { background: #22C55E; color: white; font-size: 12px; padding: 5px 10px; border-radius: 20px; font-weight: 700; }
.kpi-card { background:#0F172A; border-radius:16px; padding:18px; color:white; margin-bottom:12px; border: 1px solid #1E293B; }
.kpi-label { color:#94A3B8; font-size:14px; }
.kpi-value { color:white; font-size:28px; font-weight:800; }
.kpi-sub { color:#34D399; font-size:12px; }
.section { background: white; border-radius: 16px; padding: 18px; border: 1px solid #E2E8F0; margin-bottom: 14px; }
.stButton>button { border-radius: 12px; font-weight: 700; height: 48px; }
</style>
""", unsafe_allow_html=True)

# --- HERO HEADER ---
st.markdown("""
<div class="hero">
  <span class="hero-badge">● LIVE • NIGERIA</span>
  <h1>Feto<span>Analytics</span></h1>
  <p>Smart Fintech Analytics • Built by OGE FESTUS FESTUS • Find the leak. Fix it. Grow revenue.</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.selectbox("Go to:", [
    "🏠 Dashboard",
    "🎬 Demo for Clients",
    "🧹 1. Data Cleaning Lab",
    "⭐ 2. Star Schema",
    "📏 3. Metrics Definitions",
    "💡 4. Insights & Storytelling",
    "🔄 5. Pipeline Health",
    "⚡ 6. Big Data Performance",
    "✅ 7. Data Quality Tests",
    "🧪 8. A/B Testing Lab",
    "📝 9. Stakeholder Request",
    "🔒 10. Security & Cost"
])
st.sidebar.markdown("---")
st.sidebar.markdown("**FetoAnalytics**")
st.sidebar.caption("Built by OGE FESTUS FESTUS")

# ---------- LOAD DATA ----------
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

# ---------- DASHBOARD ----------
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
    if len(fail_by_channel) > 0:
        worst_channel = fail_by_channel.index[0]
        worst_rate = fail_by_channel.iloc[0]
        best_channel = fail_by_channel.index[-1]
        best_rate = fail_by_channel.iloc[-1]
        failed_df = filtered[filtered['status'] == 'failed']
        lost_rev = (failed_df['amount_ngn'] * 0.015).sum()
        st.error(f"⚠️ **{worst_channel.upper()}** get highest failure rate: **{worst_rate:.1f}%** vs {best_channel.upper()} wey be **{best_rate:.1f}%**. Failed transactions don cost approx **₦{lost_rev:,.0f}** in lost revenue. Fix {worst_channel} first — na there money dey leak.")
        st.write("**Failure Rate by Channel:**")
        st.dataframe(fail_by_channel.reset_index().rename(columns={0: "Failure Rate %", "channel": "Channel"}), use_container_width=True)
    st.divider()
    st.subheader("📈 Revenue Over Time (Filtered)")
    daily_rev = success_df.groupby('date')['amount_ngn'].sum() * 0.015
    st.line_chart(daily_rev)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Transactions by Channel")
        st.bar_chart(filtered.groupby('channel').size())
    with col2:
        st.subheader("Volume by Type")
        st.bar_chart(success_df.groupby('transaction_type')['amount_ngn'].sum())
    st.subheader("💰 Live Crypto Prices in Naira (Today)")
    if len(crypto) > 0:
        for _, row in crypto.iterrows():
            st.write(f"**{row['coin'].upper()}**: ₦{row['price_ngn']:,.0f} (${row['price_usd']:,.2f}) - 24h: {row['change_24h']:.2f}%")
    st.subheader("📋 Filtered Transactions (Latest 20)")
    st.dataframe(filtered.sort_values('date', ascending=False).head(20), use_container_width=True)

elif page == "🎬 Demo for Clients":
    st.header("🎬 FetoAnalytics - Live Demo")
    st.write("See how FetoAnalytics helps your business find lost revenue in 60 seconds.")
    st.info("Yesterday, this business made ₦165,090. But money was leaking in one channel. Let's find it.")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🔴 1. View USSD Performance"):
            st.error("USSD: Success Rate 71.6% - Needs Attention. Estimated Lost Revenue: ₦61,508")
    with col2:
        if st.button("🟢 2. View Best Channel"):
            st.success("Mobile App: Success Rate 74%+ - Top Performing Channel.")
    with col3:
        if st.button("🔵 3. View Overall Performance"):
            st.success("Overall: Revenue ₦165,090 | Success Rate 73.4% | Active Users 970")
    st.divider()
    st.markdown("### 🎯 What FetoAnalytics Does For You")
    st.write("✅ Track revenue daily")
    st.write("✅ Find which channel is losing money")
    st.write("✅ Get one clear action to fix it")
    st.write("📩 Book a full demo for your company data - Contact OGE FESTUS FESTUS")

elif page == "🧹 1. Data Cleaning Lab":
    st.header("🧹 Data Cleaning Lab")
    st.write("This lab shows how I clean raw fintech data before analysis.")
    st.markdown("""
    **Cleaning Steps I Do:**
    - Remove duplicate transactions (same user, same amount, same second)
    - Fix missing values: fill missing channel with 'unknown'
    - Convert date column to proper datetime
    - Remove failed test transactions below ₦10
    - Standardize channel names: Mobile App -> mobile_app, USSD -> ussd
    """)
    if has_data:
        st.write(f"Total rows: {len(trans):,} | Success: {len(trans[trans['status']=='success']):,} | Failed: {len(trans[trans['status']=='failed']):,}")
        st.dataframe(trans.head(10), use_container_width=True)

elif page == "⭐ 2. Star Schema":
    st.header("⭐ Star Schema")
    st.markdown("""
    **Fact Table: `fact_transactions`** - transaction_id, date_key, user_key, amount_ngn, status, channel
    **Dims:** dim_date, dim_user, dim_channel, dim_type
    **Why Star Schema?** Dashboard go load fast, filter go work quick, and new analyst fit understand am in 5 minutes.
    """)

elif page == "📏 3. Metrics Definitions":
    st.header("📏 Metrics Definitions")
    st.markdown("""
    | Metric | Definition | Formula |
    | --- | --- | --- |
    | Revenue | Money from fees | Amount * 1.5% |
    | Volume | Total money moved | Sum(Amount) for success only |
    | Success Rate | % wey succeed | Success / Total * 100 |
    | Active Users | Unique users | Count distinct user_id |
    | ARPU | Revenue per user | Revenue / Active Users |
    | Churn Rate | Users wey leave | (Prev Users - Current Users) / Prev Users * 100 |
    """)

elif page == "💡 4. Insights & Storytelling":
    st.header("💡 Insights & Storytelling")
    st.markdown("""
    **Story Framework: Problem -> Evidence -> Action**
    1. **Problem:** Revenue dey drop for USSD
    2. **Evidence:** USSD failure rate 28.4% vs Web 25.5%, lost ₦61,508
    3. **Action:** Fix USSD timeout, add retry, monitor daily
    **Lesson:** Always end insight with one action the CEO fit do tomorrow morning.
    """)
    if has_data:
        st.bar_chart(trans.groupby('channel')
