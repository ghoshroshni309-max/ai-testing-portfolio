import pandas as pd

def load():
    return pd.DataFrame({
        "age": [25, 40, None, 35, 35, 52, -5, 29, 61, 33],
        "defaulted": [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    })

def test_no_invalid_ages():
    df = load()
    assert (df["age"].dropna() >= 18).all(), "Found applicants under 18"

def test_default_class_not_too_rare():
    df = load()
    assert df["defaulted"].mean() >= 0.15, "Default class under 15%: model will ignore it"