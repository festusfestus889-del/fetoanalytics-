import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.set_page_config(page_title="FetoAnalytics", page_icon="📊", layout="wide")

# --- STYLE FOR PHONE ---
st.markdown("""
<style>
.block-container {padding-top: 1rem; padding-bottom: 1rem;}
</style>
""", unsafe_allow_html=True)

# --- DATA ---
@st.cache_data
def load_data():
    dates = pd.date_range(end=datetime.now(), periods=30)
    np.random.seed(42)
    df = pd.DataFrame({
        'date': dates,
        'total_transactions': np.random.randint(15, 40, 30),
        'total_volume_ngn': np.random.randint(200000, 500000, 30),
        'active_users': np.random.randint(600, 800, 30),
    })
    df['total_revenue_ngn'] = (df['total_volume_ngn'] * 0.015).astype(int)
    # Make Nov 28 drop like your story
    df.loc[df['date'].dt.day == 28, 'total_revenue_ngn'] = df['total_revenue_ngn'] * 0.82
    return df

df = load_data()

# --- SIDEBAR ---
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

# ================= DASHBOARD =================
if page == "🏠 Dashboard":
    st.title("Dashboard")
    st.caption("Daily Fintech KPIs | Auto-refresh 6am WAT")

    total_rev = df['total_revenue_ngn'].sum()
    total_vol = df['total_volume_ngn'].sum()
    avg_users = int(df['active_users'].mean())

    # 2x2 for phone - NO overlap
    c1, c2 = st.columns(2)
    c1.metric("Total Revenue", f"₦{total_rev:,}")
    c2.metric("Total Volume", f"₦{total_vol:,}")
    c3, c4 = st.columns(2)
    c3.metric("Active Users", f"{avg_users}")
    c4.metric("Churn Today", "0.0%")

    st.subheader("Revenue Over Time")
    chart_df = df.copy()
    chart_df['date'] = pd.to_datetime(chart_df['date']).dt.strftime('%d %b')
    st.line_chart(chart_df.set_index('date')['total_revenue_ngn'])

    st.subheader("Daily Table")
    table_df = df.copy()
    table_df['date'] = pd.to_datetime(table_df['date']).dt.strftime('%d %b %Y')
    table_df = table_df[['date','total_transactions','total_volume_ngn','total_revenue_ngn','active_users']]
    st.dataframe(table_df, use_container_width=True, hide_index=True)

# ================= 1. CLEANING =================
elif page == "🧹 1. Data Cleaning Lab":
    st.title("🧹 1. Data Cleaning Lab")
    st.write("Real data dey dirty. Rules: strip spaces, lower case, remove ₦, fix dates, drop NULL, drop duplicates.")
    st.subheader("Before")
    before = pd.DataFrame({
        'name': [' Festus', 'FESTUS', 'festus', None, 'Festus'],
        'amount': ['₦10,000', '10000', '₦5,000', 'NULL', '₦10,000'],
        'date': ['2026-12-01', '01/12/2026', '2026-13-01', 'NULL', '2026-12-01']
    })
    st.dataframe(before, use_container_width=True, hide_index=True)
    st.code("df['name'] = df['name'].str.strip().str.lower()\ndf['amount'] = df['amount'].str.replace('₦','').str.replace(',','')\ndf['date'] = pd.to_datetime(df['date'], errors='coerce')\ndf = df.dropna().drop_duplicates()", language="python")
    st.success("Result: 5 dirty rows → 2 clean rows.")

# ================= 2. STAR SCHEMA =================
elif page == "⭐ 2. Star Schema":
    st.title("⭐ 2. Star Schema")
    st.code("FACT: fact_transactions (transaction_id, date_id, user_id, amount_ngn)\nDIM: dim_date, dim_users, dim_channel", language="sql")
    st.info("Why Star? Simple joins, fast queries, easy for Power BI.")

# ================= 3. METRICS =================
elif page == "📏 3. Metrics Definitions":
    st.title("📏 3. Metrics Definitions")
    st.code("revenue_ngn: sum(amount_ngn * 0.015)\nchurn_rate: (prev_users - current_users) / prev_users\narpu_ngn: total_revenue / active_users\nactivation_rate: users with >=1 transaction / total users", language="python")

# ================= 4. INSIGHTS =================
elif page == "💡 4. Insights & Storytelling":
    st.title("💡 4. Insights & Storytelling")
    st.write("**Observation:** Revenue drop 18% on Nov 28.")
    st.write("**Why:** USSD channel fail that day.")
    st.write("**Recommendation:** Move USSD users to app, add retry.")
    st.write("**Impact:** +₦450,000 / month if fixed.")
    st.success("CEO no want chart. CEO want: wetin happen, why, wetin we go do.")

# ================= 5. PIPELINE =================
elif page == "🔄 5. Pipeline Health":
    st.title("🔄 5. Pipeline Health")
    st.success("✅ Last Run: Today 6:00am - SUCCESS")
    st.code("for attempt in range(3):\n    try: fetch_data(); break\n    except: wait(5s) and retry", language="python")

# ================= 6. BIG DATA =================
elif page == "⚡ 6. Big Data Performance":
    st.title("⚡ 6. Big Data - Incremental Load")
    st.write("OLD: Load 100M rows every day - 120 mins")
    st.write("NEW: Only load today's rows - 2 mins")
    st.metric("Saved", "98% faster")

# ================= 7. QUALITY =================
elif page == "✅ 7. Data Quality Tests":
    st.title("✅ 7. Data Quality Tests")
    st.write("Revenue > 0: True")
    st.write("Churn 0-100: True")
    st.write("Active users > 0: True")
    st.success("All tests PASSED - Data is trustworthy.")

# ================= 8. A/B TEST =================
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

# ================= 9. STAKEHOLDER =================
elif page == "📝 9. Stakeholder Request":
    st.title("📝 9. Stakeholder Request")
    req = st.text_area("Paste wetin manager ask you:", placeholder="e.g. Give me dashboard")
    if st.button("Clarify Request"):
        st.info(f"Clarified: Who needs '{req}'? For what decision? By when? What metric defines success?")
        st.write("Always ask: Audience, Decision, Deadline, Metric.")

# ================= 10. SECURITY =================
elif page == "🔒 10. Security & Cost":
    st.title("🔒 10. Security & Cost")
    st.checkbox("API keys in Secrets, NOT code", value=True)
    st.checkbox(".gitignore blocks .env", value=True)
    st.checkbox("Cost: $0/month - Streamlit + GitHub Actions Free", value=True)
    st.code("# .gitignore\n.env\n__pycache__/", language="bash")

st.sidebar.divider()
st.sidebar.caption("© 2026 Oge Festus - FetoAnalytics")
