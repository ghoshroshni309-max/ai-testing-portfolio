import pandas as pd
def data_quality_report(df):
    report = {      
    "total_rows": len(df),
    "missing_values" : int(df.isnull().sum().sum()),
    "duplicate_rows" :int( df.duplicated().sum()),
    "invalid_ages" : int((df["age"] < 18).sum()),
    "default_rate": float(df["defaulted"].mean()),
    }
    return report

if __name__ == "__main__":
    df = pd.read_csv("loan_data.csv")
    report = data_quality_report(df)
    for name, value in report.items():
        print(f"{name}: {value}")