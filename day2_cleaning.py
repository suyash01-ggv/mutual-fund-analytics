
import pandas as pd

df = pd.read_csv("data/raw/1788499985420-bb134abf-07_scheme_performance.csv")

print("Original Shape:", df.shape)

# Remove duplicate schemes
df = df.drop_duplicates(subset=["amfi_code"])

# Remove rows with missing AMFI codes
df = df.dropna(subset=["amfi_code"])

# Remove invalid negative expense ratios
df = df[df["expense_ratio_pct"] >= 0]

# Save cleaned data
df.to_csv("data/processed/cleaned_scheme_performance.csv", index=False)

print("\nCleaned Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nScheme Performance cleaned successfully!")
