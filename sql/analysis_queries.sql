-- FinGuard AI (synthetic)
SELECT COUNT(*) txns, SUM(is_fraud) fraud, ROUND(100.0*AVG(is_fraud),2) fraud_pct FROM transactions;
SELECT channel, COUNT(*) txns, SUM(is_fraud) fraud, ROUND(100.0*AVG(is_fraud),2) fraud_pct FROM transactions GROUP BY channel ORDER BY fraud_pct DESC;
SELECT txn_type, SUM(amount_ngn) amount, SUM(is_fraud) fraud FROM transactions GROUP BY txn_type;
SELECT risk_band, COUNT(*) txns, ROUND(100.0*AVG(is_fraud),2) actual_fraud_pct FROM transactions_scored GROUP BY risk_band;
SELECT hour, COUNT(*) txns, SUM(is_fraud) fraud FROM transactions GROUP BY hour ORDER BY hour;
SELECT * FROM transactions_scored WHERE flagged=1 ORDER BY risk_score DESC LIMIT 50;
