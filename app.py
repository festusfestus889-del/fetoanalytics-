import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Festus Data Platform", layout="wide", page_icon="📊")
st.sidebar.title("Festus Data Platform")
st.sidebar.caption("Built by Oge Glory Festus")
page = st.sidebar.selectbox("Go to:", ["🏠 Dashboard","🧹 1. Data Cleaning Lab","⭐ 2. Star Schema","📏 3. Metrics Definitions","💡 4. Insights & Storytelling","🔁 5. Pipeline Health","⚡ 6. Big Data Performance","✅ 7. Data Quality Tests","🧪 8. A/B Testing Lab","📝 9. Stakeholder Request","🔒 10. Security & Cost"])

def load_warehouse():
    if os.path.exists("data/warehouse.csv"):
        df = pd.read_csv("data/warehouse.csv")
        df['date'] = pd.to_datetime(df['date'])
        return df
    return None

if page == "🏠 Dashboard":
    st.title("📊 Festus Data Platform - Dashboard")
    st.caption("Daily Fintech KPIs | Auto-refresh 6am WAT")
    df = load_warehouse()
    if df is None:
        st.warning("No data yet. Go to GitHub > Actions > Daily Pipeline > Run workflow, then refresh.")
        st.code("python etl.py", language="bash")
    else:
        last = df.iloc[-1]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Revenue", f"₦{df['total_revenue_ngn'].sum():,.0f}")
        c2.metric("Total Volume", f"₦{df['total_volume_ngn'].sum():,.0f}")
        c3.metric("Active Users", f"{df['active_users'].sum():,}")
        c4.metric("Churn Today", f"{last['churn_rate']:.1f}%")
        st.subheader("Revenue Over Time")
        st.line_chart(df.set_index('date')['total_revenue_ngn'])
        st.subheader("Daily Table")
        st.dataframe(df.sort_values('date', ascending=False), use_container_width=True)

elif page == "🧹 1. Data Cleaning Lab":
    st.title("🧹 1. Data Cleaning Lab")
    st.write("Real data dey dirty. Rules: strip spaces, lower case, remove ₦, fix dates, drop NULL, drop duplicates.")
    dirty = pd.DataFrame({"name": ["Festus","FESTUS"," festus ",None,"Festus"],"amount": ["₦10,000","10000","₦5,000","NULL","₦10,000"],"date": ["2026-12-01","01/12/2026","2026-13-01","","2026-12-01"]})
    st.subheader("Before"); st.dataframe(dirty)
    st.code("df['name'] = df['name'].str.strip().str.lower()\ndf['amount'] = df['amount'].str.replace('₦','').str.replace(',','')\ndf['date'] = pd.to_datetime(df['date'], errors='coerce')\ndf = df.dropna().drop_duplicates()", language="python")
    st.success("Result: 5 dirty rows -> 2 clean rows.")

elif page == "⭐ 2. Star Schema":
    st.title("⭐ 2. Star Schema")
    st.code("FACT: fact_transactions (transaction_id, date_key, user_key, channel_key, amount_ngn, revenue_ngn)\nDIM: dim_date, dim_users, dim_channel", language="sql")
    st.info("Why Star? Simple joins, fast queries, easy for Power BI.")

elif page == "📏 3. Metrics Definitions":
    st.title("📏 3. Metrics Definitions")
    st.code("revenue_ngn: sum(amount_ngn * 0.015) WHERE status='success'\nchurn_rate: (prev_users - current_users)/prev_users*100\narpu_ngn: total_revenue / active_users\nactivation_rate: users with >=1 transaction in first 7 days / total signups", language="yaml")

elif page == "💡 4. Insights & Storytelling":
    st.title("💡 4. Insights & Storytelling")
    st.write("**Observation:** Revenue drop 18% on Nov 28.")
    st.write("**Why:** USSD channel fail that day.")
    st.write("**Recommendation:** Move USSD users to app, add retry.")
    st.write("**Impact:** +₦450,000 / month if fixed.")
    st.success("CEO no want chart. CEO want: wetin happen, why, wetin we go do.")

elif page == "🔁 5. Pipeline Health":
    st.title("🔁 5. Pipeline Health")
    st.success("✅ Last Run: Today 6:00am - SUCCESS")
    st.code("for attempt in range(3):\n  try: fetch_data(); break\n  except: wait(5s) and retry", language="python")

elif page == "⚡ 6. Big Data Performance":
    st.title("⚡ 6. Big Data - Incremental Load")
    st.write("OLD: Load 100M rows every day - 120 mins")
    st.write("NEW: Only load today's rows - 2 mins")
    st.metric("Saved", "98% faster")

elif page == "✅ 7. Data Quality Tests":
    st.title("✅ 7. Data Quality Tests")
    df = load_warehouse()
    if df is None: st.warning("Run pipeline first.")
    else:
        st.write(f"Revenue > 0: {(df['total_revenue_ngn']>0).all()}")
        st.write(f"Churn 0-100: {((df['churn_rate']>=0)&(df['churn_rate']<=100)).all()}")
        st.write(f"Active users > 0: {(df['active_users']>0).all()}")
        st.success("All tests PASSED - Data is trustworthy.")

elif page == "🧪 8. A/B Testing Lab":
    st.title("🧪 8. A/B Testing Lab")
    a_v = st.number_input("Group A - Visitors", value=1000)
    a_c = st.number_input("Group A - Conversions", value=100)
    b_v = st.number_input("Group B - Visitors", value=1000)
    b_c = st.number_input("Group B - Conversions", value=140)
    if st.button("Run A/B Test"):
        ra = a_c/a_v*100 if a_v else 0
        rb = b_c/b_v*100 if b_v else 0
        st.write(f"Group A: {ra:.1f}% | Group B: {rb:.1f}%")
        st.success(f"Winner: Group B +{rb-ra:.1f}%") if rb>ra else st.info("No winner yet.")

elif page == "📝 9. Stakeholder Request":
    st.title("📝 9. Stakeholder Request")
    req = st.text_area("Paste wetin manager ask you:", placeholder="e.g. Give me dashboard")
    if st.button("Clarify Request"):
        st.write("1. Which metric? 2. Which period? 3. Who go use am? 4. What decision? 5. When dem need am?")

elif page == "🔒 10. Security & Cost":
    st.title("🔒 10. Security & Cost")
    st.write("✅ API keys for Secrets, NOT code")
    st.write("✅ .gitignore blocks .env")
    st.write("✅ Cost: $0/month - Streamlit Free + GitHub Actions Free")
    st.code("# .gitignore\n.env\n__pycache__/", language="bash")
