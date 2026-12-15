import streamlit as st
import pandas as pd

st.set_page_config(page_title="Festus Fintech - Daily KPI", layout="wide", page_icon="📊")
st.title("📊 Festus Fintech - Daily KPI Dashboard")
st.caption("Auto-refreshes daily at 6am WAT | Data: CoinGecko + Fintech Transactions")

try:
    df = pd.read_csv("data/warehouse.csv")
    crypto = pd.read_csv("data/crypto.csv")
    trans = pd.read_csv("data/transactions.csv")
    df['date'] = pd.to_datetime(df['date'])
    trans['date'] = pd.to_datetime(trans['date'])
except FileNotFoundError:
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

c1, c2, c3, c4 = st.columns(4)
c1.metric("Revenue (Filtered)", f"₦{total_rev:,.0f}")
c2.metric("Volume (Filtered)", f"₦{total_vol:,.0f}")
c3.metric("Success Rate", f"{success_rate:.1f}%")
c4.metric("Active Users", f"{active_users:,}")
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
else:
    st.info("No data for this filter. Change filter.")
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
st.caption("Built by Oge Festus Festus | Filter am, find the leak, fix am.")
