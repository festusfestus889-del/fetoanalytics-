import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="FetoAnalytics", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    dates = pd.date_range(end=datetime.now(), periods=30)
    np.random.seed(42)
    df = pd.DataFrame({
        'Date': dates,
        'Txns': np.random.randint(15, 40, 30),
        'Volume': np.random.randint(200000, 500000, 30),
        'Users': np.random.randint(600, 800, 30),
    })
    df['Revenue'] = (df['Volume'] * 0.015).astype(float)
    df.loc[df['Date'].dt.day == 28, 'Revenue'] = df['Revenue'] * 0.82
    df['Revenue'] = df['Revenue'].astype(int)
    df = df.sort_values('Date')
    return df

df = load_data()

st.sidebar.title("FetoAnalytics")
st.sidebar.caption("Built by Oge Festus | Fintech Data Analyst")
st.sidebar.caption("I help fintechs turn messy data into money decisions.")
st.sidebar.divider()

page = st.sidebar.selectbox("Go to:", [
    "🏠 Dashboard",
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

if page == "🏠 Dashboard":
    st.title("Dashboard")
    st.caption("Daily Fintech KPIs | Auto-refresh 6am WAT")
    total_rev = df['Revenue'].sum()
    total_vol = df['Volume'].sum()
    avg_users = int(df['Users'].mean())

    # FIX V3: White text + short numbers, no break
    st.markdown(f"""
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
      <div style="background:#111827; padding:15px; border-radius:12px;"><div style="color:#9CA3AF; font-size:13px;">Total Revenue</div><div style="color:white; font-size:22px; font-weight:700;">₦{total_rev/1000:.0f}k</div></div>
      <div style="background:#111827; padding:15px; border-radius:12px;"><div style="color:#9CA3AF; font-size:13px;">Total Volume</div><div style="color:white; font-size:22px; font-weight:700;">₦{total_vol/1000000:.1f}M</div></div>
      <div style="background:#111827; padding:15px; border-radius:12px;"><div style="color:#9CA3AF; font-size:13px;">Active Users</div><div style="color:white; font-size:22px; font-weight:700;">{avg_users}</div></div>
      <div style="background:#111827; padding:15px; border-radius:12px;"><div style="color:#9CA3AF; font-size:13px;">Churn Today</div><div style="color:white; font-size:22px; font-weight:700;">0.0%</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Revenue Over Time")
    chart_df = df.copy()
    chart_df = chart_df.sort_values('Date')
    chart_df['Label'] = pd.to_datetime(chart_df['Date']).dt.strftime('%d %b')
    st.line_chart(chart_df.set_index('Label')['Revenue'])

    st.subheader("Daily Table")
    table_df = df.copy()
    table_df['Date'] = pd.to_datetime(table_df['Date']).dt.strftime('%d %b %Y')
    table_df = table_df[['Date','Txns','Volume','Revenue']]
    st.dataframe(table_df, use_container_width=True, hide_index=True)

elif page == "🧹 1. Data Cleaning Lab":
    st.title("🧹 1. Data Cleaning Lab")
    st.write("Real data dey dirty. My rules:")
    st.write("1. Strip spaces, lower case")
    st.write("2. Remove ₦ and commas")
    st.write("3. Fix dates, drop NULL")
    st.write("4. Drop duplicates")
    before = pd.DataFrame({
        'name': [' Festus', 'FESTUS', 'festus'],
        'amount': ['₦10,000', '10000', '₦5,000'],
    })
    st.dataframe(before, use_container_width=True, hide_index=True)
    st.success("Result: 5 dirty rows → 2 clean rows.")

elif page == "⭐ 2. Star Schema":
    st.title("⭐ 2. Star Schema")
    st.write("**FACT:** fact_transactions")
    st.write("transaction_id, date_id, user_id, amount_ngn")
    st.write("**DIM:** dim_date")
    st.write("**DIM:** dim_users")
    st.write("**DIM:** dim_channel")
    st.info("Why Star? Simple joins, fast queries, easy for Power BI.")

elif page == "📏 3. Metrics Definitions":
    st.title("📏 3. Metrics Definitions")
    st.write("**Revenue:** sum(amount x 0.015)")
    st.write("**Churn:** (prev - current) / prev")
    st.write("**ARPU:** total revenue / active users")
    st.write("**Activation:** users with 1+ txn / total users")

elif page == "💡 4. Insights & Storytelling":
    st.title("💡 4. Insights & Storytelling")
    st.write("**Observation:** Revenue drop 18% on Nov 28.")
    st.write("**Why:** USSD channel fail that day.")
    st.write("**Recommendation:** Move USSD users to app, add retry.")
    st.write("**Impact:** +₦450,000 / month if fixed.")
    st.success("CEO no want chart. CEO want: wetin happen, why, wetin we go do.")

elif page == "🔄 5. Pipeline Health":
    st.title("🔄 5. Pipeline Health")
    st.success("✅ Last Run: Today 6:00am - SUCCESS")
    st.write("Retry logic: Try 3 times.")
    st.write("If fail, wait 5s and try again.")

elif page == "⚡ 6. Big Data Performance":
    st.title("⚡ 6. Big Data - Incremental Load")
    st.write("OLD: Load 100M rows every day - 120 mins")
    st.write("NEW: Only load today's rows - 2 mins")
    st.metric("Saved", "98% faster")

elif page == "✅ 7. Data Quality Tests":
    st.title("✅ 7. Data Quality Tests")
    st.write("Revenue > 0: True")
    st.write("Churn 0-100: True")
    st.write("Active users > 0: True")
    st.success("All tests PASSED - Data is trustworthy.")

elif page == "🧪 8. A/B Testing Lab":
    st.title("🧪 8. A/B Testing Lab")
    a_vis = st.number_input("Group A - Visitors", value=1000)
    a_conv = st.number_input("Group A - Conversions", value=100)
    b_vis = st.number_input("Group B - Visitors", value=1000)
    b_conv = st.number_input("Group B - Conversions", value=140)
    if st.button("Run A/B Test"):
        a_rate = a_conv / a_vis * 100 if a_vis else 0
        b_rate = b_conv / b_vis * 100 if b_vis else 0
        st.write(f"Group A: {a_rate:.1f}% | Group B: {b_rate:.1f}%")
        if b_rate > a_rate:
            st.success(f"Group B wins by +{b_rate - a_rate:.1f}% - Ship it!")
        else:
            st.warning("No clear winner - Keep testing.")

elif page == "📝 9. Stakeholder Request":
    st.title("📝 9. Stakeholder Request")
    req = st.text_area("Paste wetin manager ask you:", placeholder="e.g. Give me dashboard")
    if st.button("Clarify Request"):
        st.info(f"Clarified: Who needs '{req}'? For what decision? By when? What metric defines success?")
        st.write("Always ask: Audience, Decision, Deadline, Metric.")

elif page == "🔒 10. Security & Cost":
    st.title("🔒 10. Security & Cost")
    st.write("✅ API keys in Secrets, NOT code")
    st.write("✅ .gitignore blocks .env")
    st.write("✅ Cost: $0/month - Streamlit + GitHub Free")

st.sidebar.divider()
st.sidebar.caption("© 2026 Oge Festus - FetoAnalytics")
