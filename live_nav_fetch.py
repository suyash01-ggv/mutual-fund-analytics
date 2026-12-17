
import requests
import pandas as pd

funds = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

summary = []

for name, code in funds.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data["data"])

    df["scheme_code"] = code
    df["fund_name"] = name

    df["date"] = pd.to_datetime(
        df["date"], format="%d-%m-%Y"
    )

    df["nav"] = pd.to_numeric(df["nav"])

    df.to_csv(f"data/raw/{code}_nav.csv", index=False)

    summary.append({
        "fund_name": name,
        "scheme_code": code,
        "records": len(df)
    })

    print(name, "downloaded:", len(df))

pd.DataFrame(summary).to_csv(
    "reports/nav_download_summary.csv", index=False
)

print("\nNAV data and summary saved successfully!")
