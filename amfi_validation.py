
import pandas as pd

fund = pd.read_csv("data/raw/1788499983024-b042c300-01_fund_master.csv")

nav = pd.read_csv("data/raw/1788499983331-4389156d-02_nav_history.csv")

fund_codes = set(fund["amfi_code"].dropna())
nav_codes = set(nav["amfi_code"].dropna())

matched = fund_codes.intersection(nav_codes)
missing = fund_codes - nav_codes

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))
print("Matched Codes:", len(matched))
print("Missing Codes:", len(missing))

print("\nMissing AMFI Codes:")
print(missing)

result = pd.DataFrame({
    "amfi_code": list(fund_codes),
    "available_in_nav": [code in nav_codes for code in fund_codes]
})

result.to_csv("reports/amfi_validation.csv", index=False)

print("\nValidation report saved successfully!")
