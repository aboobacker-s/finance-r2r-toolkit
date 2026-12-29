# Finance R2R Toolkit

A small, practical Record to Report (R2R) portfolio project by **Aboobacker S** — MBA (Finance & HR), B.Com (Finance), with contract-based R2R process training at Accenture.

This project shows, with sample data, the core month-end close work I was trained on: bank reconciliation, journal entries, accruals, and a simple close checklist. All data here is fictional sample data created for learning and demonstration.

## What's inside

| File | What it does |
| --- | --- |
| `src/bank_reconciliation.py` | Matches bank statement lines against cashbook entries and lists unmatched items on both sides |
| `src/journal_entries.py` | Builds balanced journal entries (debits = credits check) for common month-end postings |
| `src/accrual_schedule.py` | Calculates monthly accrual and prepayment release schedules |
| `data/sample_bank_statement.csv` | Fictional bank statement lines |
| `data/sample_cashbook.csv` | Fictional cashbook entries |
| `docs/month_end_close_checklist.md` | Month-end close checklist based on R2R training (WD-3 to WD+2) |
| `docs/r2r_concepts.md` | Short notes on R2R, P2P, O2C, accruals, prepayments and reconciliations |

## Run it

```bash
python3 src/bank_reconciliation.py
python3 src/journal_entries.py
python3 src/accrual_schedule.py
```

No external libraries needed — plain Python 3.

## Skills demonstrated

- Record to Report (R2R) · General Ledger · Journal Entries
- Bank Reconciliation · Balance Sheet Reconciliation · Cashbook
- Month-End Close · Accruals · Prepayments
- Accounts Payable (AP) · Accounts Receivable (AR)
- Procure to Pay (P2P) · Order to Cash (O2C) concepts
- Oracle FCF (Fusion Cloud Financials) module — theoretical training exposure during R2R process training (no live hands-on work)
- Microsoft Excel · Tally Prime · MIS Reporting

## About me

Finance Operations Associate (contract, R2R process training) at Accenture since August 2026. MBA in Finance & HR from PET Engineering College (2025), B.Com in Finance from Sadakathullah Appa College (2023). Based in Chennai, open to relocate.

📧 aboo.backer.s2003@gmail.com
