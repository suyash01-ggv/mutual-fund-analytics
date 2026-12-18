
# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview
This project analyzes mutual fund data using Python, Pandas, SQLite and SQL.

## 2. Database Tables

### dim_fund
Stores mutual fund scheme information.

| Column | Description |
|---|---|
| amfi_code | Unique scheme identifier |
| fund_house | Mutual fund company |
| scheme_name | Name of the scheme |
| category | Scheme category |
| sub_category | Scheme subcategory |
| plan | Direct or Regular plan |
| launch_date | Scheme launch date |
| benchmark | Benchmark index |
| expense_ratio_pct | Expense ratio percentage |
| exit_load_pct | Exit load percentage |
| min_sip_amount | Minimum SIP amount |
| min_lumpsum_amount | Minimum lump sum amount |
| fund_manager | Fund manager name |
| risk_category | Scheme risk category |
| sebi_category_code | SEBI category code |

### dim_date
Stores calendar information.

| Column | Description |
|---|---|
| date | Date in YYYY-MM-DD format |
| year | Calendar year |
| month | Calendar month |
| day | Day of month |

### fact_nav
Stores historical Net Asset Value data.

| Column | Description |
|---|---|
| amfi_code | Scheme identifier |
| date | NAV date |
| nav | Net Asset Value |

### fact_transactions
Stores investor transaction details.

| Column | Description |
|---|---|
| investor_id | Investor identifier |
| transaction_date | Transaction date |
| amfi_code | Scheme identifier |
| transaction_type | SIP, Lumpsum or Redemption |
| amount_inr | Transaction amount in INR |
| state | Investor state |
| city | Investor city |
| city_tier | City classification |
| age_group | Investor age group |
| gender | Investor gender |
| annual_income_lakh | Annual income in lakhs |
| payment_mode | Transaction payment method |
| kyc_status | KYC verification status |

## 3. Database Relationships

- dim_fund connects to fact_nav through amfi_code.
- dim_fund connects to fact_transactions through amfi_code.
- dim_date connects to fact_nav through date.
- dim_date connects to fact_transactions through transaction_date.

## 4. Data Cleaning

- Converted date columns into proper date formats.
- Sorted NAV records by scheme and date.
- Removed duplicate NAV records.
- Forward-filled missing NAV values within each scheme.
- Removed non-positive NAV values.
- Standardized transaction type text.
- Removed duplicate transactions.
- Removed transactions with non-positive amounts.
- Removed duplicate scheme performance records.
- Checked missing values.

## 5. Database Summary

| Table | Records |
|---|---:|
| dim_fund | 40 |
| dim_date | 1,296 |
| fact_nav | 46,000 |
| fact_transactions | 32,778 |

## 6. Analytical Queries

1. Total number of schemes.
2. NAV records per scheme.
3. Average NAV per scheme.
4. Latest NAV for each scheme.
5. Investment amount by transaction type.
6. Monthly SIP investment.
7. Top 10 schemes by transaction amount.
8. Transactions by state.
9. Scheme count by category.
10. KYC status distribution.
