import pandas as pd
from data_quality import data_quality_report

def get_report():
    df = pd.read_csv("loan_data.csv")
    return data_quality_report(df)

def test_no_missing_values():
    assert get_report()["missing_values"] == 0, "Dataset has missing values"

def test_no_duplicates():
    assert get_report()["duplicate_rows"] == 0, "Dataset has duplicate rows"

def test_no_invalid_ages():
    assert get_report()["invalid_ages"] == 0, "Dataset has ages under 18"

def test_default_rate_ok():
    assert get_report()["default_rate"] >= 0.15, "Default rate below 15%"
