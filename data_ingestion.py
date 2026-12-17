
import pandas as pd
import os

folder = "data/raw"
files = [f for f in os.listdir(folder) if f.endswith(".csv")]

summary = []

print("Total CSV files:", len(files))

for file in files:
    df = pd.read_csv(os.path.join(folder, file))

    print("\nDataset:", file)
    print("Shape:", df.shape)
    print("Data Types:\n", df.dtypes)
    print("First 5 Rows:\n", df.head())
    print("Missing Values:\n", df.isnull().sum())
    print("Duplicate Rows:", df.duplicated().sum())

    summary.append({
        "dataset": file,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicates": df.duplicated().sum()
    })

pd.DataFrame(summary).to_csv(
    "reports/ingestion_summary.csv", index=False
)

print("\nSummary saved successfully!")
