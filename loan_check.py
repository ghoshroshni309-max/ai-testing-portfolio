import pandas as pd

data = {
    "applicant_id": [1, 2, 3, 4, 4, 6, 7, 8, 9, 10],
    "age":          [25, 40, None, 35, 35, 52, -5, 29, 61, 33],
    "income":       [30000, 85000, 52000, None, None, 91000, 47000, 38000, 120000, 56000],
    "defaulted":    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
}
df = pd.DataFrame(data)

print("Missing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nInvalid ages:", (df["age"] < 18).sum())
print("\nClass balance:\n", df["defaulted"].value_counts(normalize=True))