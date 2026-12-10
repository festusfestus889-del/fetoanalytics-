import pandas as pd
import random
from datetime import datetime, timedelta
import os

def run_pipeline():
    print(f"Pipeline started: {datetime.now()}")
    os.makedirs("data", exist_ok=True)
    random.seed(datetime.now().toordinal())

    rows = []
    today = datetime.now().date()
    for i in range(30):
        day = today - timedelta(days=29-i)
        for _ in range(random.randint(20, 50)):
            amount = random.choice([1000, 2500, 5000, 10000, 20000, 50000])
            rows.append({
                "date": day,
                "user_id": f"USER_{random.randint(1000,9999)}",
                "transaction_type": random.choice(["transfer","airtime","bill_payment","savings"]),
                "amount_ngn": amount,
                "status": random.choice(["success","success","success","failed"]),
                "channel": random.choice(["mobile_app","ussd","web"])
            })
    df = pd.DataFrame(rows)
    df = df[df['status'] == 'success'].copy()
    df['revenue_ngn'] = df['amount_ngn'] * 0.015

    daily = df.groupby('date').agg(
        total_transactions=('amount_ngn','count'),
        total_volume_ngn=('amount_ngn','sum'),
        total_revenue_ngn=('revenue_ngn','sum'),
        active_users=('user_id','nunique')
    ).reset_index()
    daily['arpu_ngn'] = daily['total_revenue_ngn'] / daily['active_users']
    daily = daily.sort_values('date')
    daily['prev_users'] = daily['active_users'].shift(1)
    daily['churn_rate'] = ((daily['prev_users'] - daily['active_users']) / daily['prev_users'] * 100).fillna(0).clip(lower=0, upper=100)

    daily.to_csv("data/warehouse.csv", index=False)
    df.to_csv("data/transactions.csv", index=False)
    print(f"Done! Saved {len(daily)} days, {len(df)} transactions")

if __name__ == "__main__":
    run_pipeline()
