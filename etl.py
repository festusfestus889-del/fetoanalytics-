# etl.py - Daily Auto Refresh Pipeline
import pandas as pd
import requests
from datetime import datetime, timedelta
import os
import random

def fetch_crypto_prices():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": "bitcoin,ethereum,tether",
            "vs_currencies": "ngn,usd",
            "include_24hr_change": "true"
        }
        res = requests.get(url, params=params, timeout=15)
        data = res.json()
        rows = []
        for coin, vals in data.items():
            rows.append({
                "date": datetime.now().date(),
                "coin": coin,
                "price_ngn": vals.get("ngn"),
                "price_usd": vals.get("usd"),
                "change_24h": vals.get("usd_24h_change"),
                "source": "CoinGecko"
            })
        return pd.DataFrame(rows)
    except Exception as e:
        print(f"Crypto API failed: {e}")
        return pd.DataFrame()

def generate_fintech_transactions():
    random.seed(datetime.now().toordinal())
    today = datetime.now().date()
    rows = []
    for i in range(30):
        day = today - timedelta(days=29-i)
        for _ in range(random.randint(20, 50)):
            amount = random.choice([1000, 2500, 5000, 10000, 15000, 20000, 50000])
            rows.append({
                "date": day,
                "user_id": f"USER_{random.randint(1000, 9999)}",
                "transaction_type": random.choice(["transfer", "airtime", "bill_payment", "savings"]),
                "amount_ngn": amount,
                "status": random.choice(["success", "success", "success", "failed"]),
                "channel": random.choice(["mobile_app", "ussd", "web"])
            })
    return pd.DataFrame(rows)

def run_pipeline():
    print(f"=== Pipeline started: {datetime.now()} ===")
    os.makedirs("data", exist_ok=True)
    crypto_df = fetch_crypto_prices()
    fintech_df = generate_fintech_transactions()

    # SAVE ALL FIRST - so we fit calculate failure rate
    fintech_df_all = fintech_df.copy()

    fintech_df['date'] = pd.to_datetime(fintech_df['date'])
    fintech_df = fintech_df[fintech_df['status'] == 'success']
    fintech_df['revenue_ngn'] = fintech_df['amount_ngn'] * 0.015

    daily = fintech_df.groupby('date').agg(
        total_transactions=('amount_ngn', 'count'),
        total_volume_ngn=('amount_ngn', 'sum'),
        total_revenue_ngn=('revenue_ngn', 'sum'),
        active_users=('user_id', 'nunique')
    ).reset_index()
    daily['date'] = pd.to_datetime(daily['date'])
    daily['arpu_ngn'] = daily['total_revenue_ngn'] / daily['active_users']
    daily = daily.sort_values('date')
    daily['prev_users'] = daily['active_users'].shift(1)
    daily['churn_rate'] = ((daily['prev_users'] - daily['active_users']) / daily['prev_users'] * 100).fillna(0).clip(lower=0)

    daily.to_csv("data/warehouse.csv", index=False)
    crypto_df.to_csv("data/crypto.csv", index=False)
    fintech_df_all.to_csv("data/transactions.csv", index=False)

    print(f"Saved: {len(daily)} days, {len(fintech_df_all)} transactions")
    print("=== Pipeline DONE ===")

if __name__ == "__main__":
    run_pipeline()
