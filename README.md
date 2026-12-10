# FetoAnalytics

**Data wey dey move, insight wey dey pay**

Built from scratch by **OGE FESTUS FESTUS**.

Live Platform for Daily Fintech KPIs — Auto-refresh every day 6am WAT.

### What FetoAnalytics Does

Every day by 6am, pipeline go run automatically:
1. Pull / generate new data
2. Clean am
3. Save am for warehouse
4. Website go update — Revenue, Churn, Activation, ARPU

No need press anything. E dey run itself.

### 10 Modules Inside FetoAnalytics

This platform solve the 10 hardest Data Analyst / Engineer problems:

1. Fault-tolerant Pipeline — Never Break
2. Star Schema — Warehouse Design
3. Metrics Layer — One Definition Everywhere
4. Data Cleaning Lab — Dirty to Clean
5. Incremental Load — Big Data Performance
6. Insights & Storytelling — CEO-ready
7. Data Quality Tests — Trustworthy Data
8. A/B Testing Lab — Test Before You Decide
9. Stakeholder Request — Vague to Clear
10. Security & Cost — $0/month, No Leaks

### Tech Stack

- Python + Pandas — ETL Pipeline
- Streamlit — Website / Dashboard
- GitHub Actions — Auto-refresh Daily 6am WAT
- SQLite / CSV Warehouse — `data/warehouse.csv`
- Cost: $0/month — Streamlit Cloud Free + GitHub Actions Free

### How To Run Locally

```bash
pip install -r requirements.txt
python etl.py
python tests.py
streamlit run app.py
