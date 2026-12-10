import pandas as pd

def run_tests():
    df = pd.read_csv("data/warehouse.csv")
    tests = []
    tests.append(("Revenue > 0", (df['total_revenue_ngn'] > 0).all()))
    tests.append(("No null date", df['date'].notna().all()))
    tests.append(("Churn 0-100", ((df['churn_rate'] >= 0) & (df['churn_rate'] <= 100)).all()))
    tests.append(("Active users > 0", (df['active_users'] > 0).all()))
    tests.append(("Warehouse not empty", len(df) > 0))
    tests.append(("Volume > Revenue", (df['total_volume_ngn'] > df['total_revenue_ngn']).all()))
    for name, passed in tests:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    return all(p for _, p in tests)

if __name__ == "__main__":
    run_tests()
