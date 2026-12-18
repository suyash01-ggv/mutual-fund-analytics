
-- 1. Total number of schemes
SELECT COUNT(*) AS total_schemes
FROM dim_fund;

-- 2. Total NAV records for each scheme
SELECT amfi_code, COUNT(*) AS total_records
FROM fact_nav
GROUP BY amfi_code
ORDER BY total_records DESC;

-- 3. Average NAV of each scheme
SELECT amfi_code, ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY amfi_code;

-- 4. Latest NAV for each scheme
SELECT f.amfi_code, f.date, f.nav
FROM fact_nav f
JOIN (
    SELECT amfi_code, MAX(date) AS latest_date
    FROM fact_nav
    GROUP BY amfi_code
) latest
ON f.amfi_code = latest.amfi_code
AND f.date = latest.latest_date;

-- 5. Total investment by transaction type
SELECT transaction_type,
       ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 6. Monthly SIP investment
SELECT strftime('%Y-%m', transaction_date) AS month,
       ROUND(SUM(amount_inr), 2) AS sip_amount
FROM fact_transactions
WHERE LOWER(transaction_type) = 'sip'
GROUP BY month
ORDER BY month;

-- 7. Top 10 schemes by transaction amount
SELECT f.scheme_name,
       ROUND(SUM(t.amount_inr), 2) AS total_amount
FROM fact_transactions t
JOIN dim_fund f
ON t.amfi_code = f.amfi_code
GROUP BY f.scheme_name
ORDER BY total_amount DESC
LIMIT 10;

-- 8. Transactions by state
SELECT state, COUNT(*) AS total_transactions,
       ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- 9. Scheme count by category
SELECT category, COUNT(*) AS total_schemes
FROM dim_fund
GROUP BY category
ORDER BY total_schemes DESC;

-- 10. KYC status distribution
SELECT kyc_status, COUNT(*) AS total_investors
FROM fact_transactions
GROUP BY kyc_status
ORDER BY total_investors DESC;
