# FinGuard AI – Fraud Detection & Risk Intelligence

A fintech fraud analytics + AI portfolio project by **Yashim Ibrahim**, Junior Data Analyst based in Kaduna, Nigeria.

> **Synthetic sample data:** 5,000 generated transactions. Not real bank/fintech data. Model performance is high because synthetic fraud patterns are clean — real-world fraud is harder.

## Live dashboard
https://spynext.github.io/finguard-ai/

## Overview
- Fraud monitoring by channel (Mobile App, USSD, POS, ATM, Web, Agent) and transaction type
- Risk signals: amount, velocity, new device, foreign location, failed attempts, night-time activity
- **AI model:** class-weighted logistic regression in pure Python, every transaction scored Low/Medium/High

## Key results (synthetic)
| KPI | Value |
|---|---|
| Transactions | 5,000 |
| Fraud cases | 157 (3.14%) |
| Fraud amount | ₦29,272,307 |
| Flagged by model | 158 |
| Test AUC | 0.989 |
| Precision / Recall | 88.9% / 88.9% |

![Fraud by channel](images/fraud_by_channel.svg)

## Files
- `index.html` — dashboard + fraud risk calculator
- `data/transactions.csv` / `data/transactions_scored.csv`
- `data/summary.json`
- `sql/analysis_queries.sql`
- `notebooks/analysis.py`
- `src/fraud_model.py` — training & scoring, pure Python
- `images/fraud_by_channel.svg`

## Skills
SQL, Python, machine learning, imbalanced classification, precision/recall/AUC, risk analytics, dashboarding.

## Connect
- LinkedIn: https://linkedin.com/in/yashim-ibrahim
- GitHub: https://github.com/SPYNEXT
