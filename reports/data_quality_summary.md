
# Mutual Fund Analytics
# Day 1 - Data Quality Summary

## 1. Dataset Overview

Total original CSV datasets: 10

All datasets were loaded using Pandas.

## 2. Data Inspection

The following checks were performed:
- Dataset shape
- Column data types
- First five records
- Missing values
- Duplicate records

## 3. Fund Master Analysis

Total schemes: 40

Fund houses, categories, subcategories and
risk categories were explored.

## 4. Live NAV Data

NAV data was fetched using MFAPI for six
mutual fund schemes.

The downloaded NAV data was saved as CSV files.

## 5. AMFI Code Validation

Fund master AMFI codes were compared
against NAV history AMFI codes.

Total master codes: 40

Total NAV codes: 40

Matched codes: 40

Missing codes: 0

## 6. Data Quality Issues

dataset,rows,columns,missing_values,duplicates
1788499980509-304c1255-08_investor_transactions.csv,32778,13,0,0
1788499982117-e3d6ab98-09_portfolio_holdings.csv,322,8,0,0
1788499982615-f9647ab2-10_benchmark_indices.csv,8050,3,0,0
1788499983024-b042c300-01_fund_master.csv,40,15,0,0
1788499983331-4389156d-02_nav_history.csv,46000,3,0,0
1788499984134-b0cbf625-03_aum_by_fund_house.csv,90,5,0,0
1788499984405-d702a6c6-04_monthly_sip_inflows.csv,48,6,12,0
1788499984721-4b860901-05_category_inflows.csv,144,3,0,0
1788499985036-da4a0c4a-06_industry_folio_count.csv,21,6,0,0
1788499985420-bb134abf-07_scheme_performance.csv,40,19,0,0

## 7. Conclusion

The initial data ingestion and validation
process was completed successfully.

The datasets are ready for further cleaning
and analysis, subject to resolving identified
data quality issues.
