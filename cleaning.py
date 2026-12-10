import pandas as pd

def clean_df(df):
    df = df.copy()
    if 'name' in df.columns:
        df['name'] = df['name'].astype(str).str.strip().str.lower()
    if 'amount' in df.columns:
        df['amount'] = df['amount'].astype(str).str.replace('₦','', regex=False).str.replace(',','', regex=False).str.replace('NULL','', regex=False)
        df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna().drop_duplicates()
    return df

if __name__ == "__main__":
    dirty = pd.DataFrame({
        "name": ["Festus", "FESTUS", " festus ", None, "Festus"],
        "amount": ["₦10,000", "10000", "₦5,000", "NULL", "₦10,000"],
        "date": ["2026-12-01", "01/12/2026", "2026-13-01", "", "2026-12-01"]
    })
    print(clean_df(dirty))
