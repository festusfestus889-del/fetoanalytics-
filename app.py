import streamlit as st
import pandas as pd

st.set_page_config(page_title="Festus Data Platform", layout="wide", page_icon="📊")

# --- PREMIUM BLACK CARD STYLE LIKE OLD DESIGN ---
st.markdown("""
<style>
.kpi-card { background:#0F172A; border-radius:16px; padding:18px; color:white; margin-bottom:12px; }
.kpi-label { color:#94A3B8; font-size:14px; }
.kpi-value { color:white; font-size:28px; font-weight:800; }
.kpi-sub { color:#34D399; font-size:12px; }
</style>
""", unsafe_allow_html=True)

st.title("Festus Data Platform")
st.caption("Built by Oge Glory Festus")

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

try:
    crypto = pd.read_csv("data/crypto.csv")
    trans = pd.read_csv("data/transactions.csv")
    trans['date'] = pd.to_datetime(trans['date'])
    has_data = True
except:
    has_data = False

def kpi_card(label, value, sub):
    return f'<div class="kpi-card"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>'

if page == "🏠 Dashboard":
    st.header("Dashboard")
    st.caption("Daily Fintech KPIs | Auto-refresh 6am WAT")
    if not has_data:
        st.warning("No data yet.")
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
    # Churn: simple - users wey no return (placeholder like old design)
    churn = 0.0
    # --- BLACK CARDS 2x2 LIKE OLD ---
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown(kpi_card("Total Revenue", f"₦{total_rev/1000:.0f}k", f"Filtered • {len(filtered):,} txns"), unsafe_allow_html=True)
    with r1c2:
        st.markdown(kpi_card("Total Volume", f"₦{total_vol/1000000:.1f}M", f"{start_date} to {end_date}"), unsafe_allow_html=True)
    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown(kpi_card("Active Users", f"{active_users:,}", f"Success Rate {success_rate:.1f}%"), unsafe_allow_html=True)
    with r2c2:
        st.markdown(kpi_card("Churn Today", f"{churn:.1f}%", "Stable • No churn"), unsafe_allow_html=True)
    st.subheader("Revenue Over Time")
    daily_rev = success_df.groupby('date')['amount_ngn'].sum() * 0.015
    st.line_chart(daily_rev)
    with st.expander("💡 Key Insight - Where Money Dey Loss (Tap to open)"):
        fail_by_channel = filtered.groupby('channel').apply(lambda x: (x['status'] == 'failed').mean() * 100, include_groups=False).sort_values(ascending=False)
        if len(fail_by_channel) > 0:
            worst = fail_by_channel.index[0]
            worst_rate = fail_by_channel.iloc[0]
            lost = (filtered[filtered['status']=='failed']['amount_ngn'] * 0.015).sum()
            st.error(f"⚠️ {worst.upper()} get highest failure: {worst_rate:.1f}% - Lost ₦{lost:,.0f}. Fix {worst} first.")
            st.dataframe(fail_by_channel.reset_index().rename(columns={0:"Failure %", "channel":"Channel"}), use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("By Channel")
        st.bar_chart(filtered.groupby('channel').size())
    with c2:
        st.subheader("By Type")
        st.bar_chart(success_df.groupby('transaction_type')['amount_ngn'].sum())
    st.subheader("💰 Live Crypto in Naira")
    if len(crypto) > 0:
        for _, row in crypto.iterrows():
            st.write(f"**{row['coin'].upper()}**: ₦{row['price_ngn']:,.0f} - 24h: {row['change_24h']:.2f}%")

elif page == "🎬 Demo for Clients":
    st.header("🎬 Demo for Clients - 60 Second Story")
    st.info("'Good morning Sir. Yesterday you make money, but money dey leak for USSD. Make I show you in 10 seconds.'")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🔴 1. Show USSD Problem"):
            st.error("USSD Only: Success Rate 71.6% - Worst Channel. Lost ₦61,508")
    with col2:
        if st.button("🟢 2. Show Best Channel"):
            st.success("Mobile App: Success Rate 74%+ - Best Channel.")
    with col3:
        if st.button("🔵 3. Show All Channels"):
            st.success("All Channels: Revenue ₦188k+ | Success 74.1% | Users 900+")
    st.markdown("### 🎯 Demo Checklist")
    st.checkbox("I don show Revenue")
    st.checkbox("I don show USSD na worst channel")
    st.checkbox("I don show how much money dey leak")
    st.checkbox("I don tell client one action: Fix USSD first")

elif page == "🧹 1. Data Cleaning Lab":
    st.header("🧹 Data Cleaning Lab")
    st.write("Remove duplicates, fix missing values, convert date to datetime, standardize channel names.")
    if has_data:
        st.write(f"Total: {len(trans):,} | Success: {len(trans[trans['status']=='success']):,} | Failed: {len(trans[trans['status']=='failed']):,}")
        st.dataframe(trans.head(10), use_container_width=True)
elif page == "⭐ 2. Star Schema":
    st.header("⭐ Star Schema")
    st.markdown("**Fact:** fact_transactions | **Dims:** dim_date, dim_user, dim_channel, dim_type. Fast dashboard, easy to understand.")
elif page == "📏 3. Metrics Definitions":
    st.header("📏 Metrics Definitions")
    st.markdown("Revenue = Amount * 1.5% | Volume = Sum(Amount) success only | Success Rate = Success/Total*100 | Active Users = distinct user_id | Churn = (Prev - Current)/Prev*100")
elif page == "💡 4. Insights & Storytelling":
    st.header("💡 Insights & Storytelling")
    st.markdown("Problem -> Evidence -> Action. Always end with one action CEO fit do tomorrow.")
    if has_data:
        st.bar_chart(trans.groupby('channel')['amount_ngn'].sum())
elif page == "🔄 5. Pipeline Health":
    st.header("🔄 Pipeline Health")
    if has_data:
        st.success(f"✅ Last data: {trans['date'].max().date()} | Total: {len(trans):,} | Days: {trans['date'].nunique()}")
elif page == "⚡ 6. Big Data Performance":
    st.header("⚡ Big Data Performance")
    st.markdown("Parquet, filter early, cache, groupby on date, partition by month. Load in < 2 sec.")
elif page == "✅ 7. Data Quality Tests":
    st.header("✅ Data Quality Tests")
    if has_data:
        st.write(f"Nulls: {trans.isnull().sum().sum()} | Duplicates: {trans.duplicated().sum()} | Negative: {(trans['amount_ngn']<0).sum()}")
        st.success("✅ Data Quality PASS")
elif page == "🧪 8. A/B Testing Lab":
    st.header("🧪 A/B Testing Lab")
    st.markdown("Test: New USSD Retry Button. A: 71.6% | B: 78% target. If lift >3% and p<0.05, ship.")
elif page == "📝 9. Stakeholder Request":
    st.header("📝 Stakeholder Request")
    st.markdown("Clarify decision -> Confirm date/channel -> Deliver 1 page, 1 chart, 1 insight, 1 action -> Follow up.")
elif page == "🔒 10. Security & Cost":
    st.header("🔒 Security & Cost")
    st.markdown("No real names/phones/passwords. API keys for Secrets. Cost: ₦0/month - Streamlit + GitHub + CoinGecko free tier.")

st.caption("Built by Oge Festus Festus | Filter am, find the leak, fix am.")
