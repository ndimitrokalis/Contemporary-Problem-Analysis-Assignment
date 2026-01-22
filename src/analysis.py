import pandas as pd

df = pd.read_csv("output/cleaned_data.csv")

print("\n=== BASIC STATS ===")
print(df.describe())

print("\n=== CORRELATIONS WITH PRODUCTIVITY ===")
print(df.corr(numeric_only=True)["productivity_score"].sort_values(ascending=False))
