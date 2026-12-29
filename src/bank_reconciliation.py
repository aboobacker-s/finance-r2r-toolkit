"""Bank reconciliation: match bank statement lines to cashbook entries.

Matching rule: same amount and same reference (or same amount within
2 days when the reference is missing). Anything left over is reported
as an unmatched item, the way it would appear on a bank reconciliation
statement at month-end.
"""
import csv
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    with open(DATA / name, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["amount"] = float(r["amount"])
        r["date"] = datetime.strptime(r["date"], "%Y-%m-%d").date()
    return rows


def reconcile(bank, cashbook):
    matched, unmatched_bank = [], []
    pool = list(cashbook)
    for line in bank:
        hit = None
        for entry in pool:
            same_amount = abs(entry["amount"] - line["amount"]) < 0.01
            same_ref = entry["reference"] and entry["reference"] == line["reference"]
            near_date = abs((entry["date"] - line["date"]).days) <= 2
            if same_amount and (same_ref or near_date):
                hit = entry
                break
        if hit:
            matched.append((line, hit))
            pool.remove(hit)
        else:
            unmatched_bank.append(line)
    return matched, unmatched_bank, pool  # pool = unmatched cashbook


def main():
    bank = load("sample_bank_statement.csv")
    cashbook = load("sample_cashbook.csv")
    matched, unmatched_bank, unmatched_cash = reconcile(bank, cashbook)

    print(f"Bank lines: {len(bank)} | Cashbook entries: {len(cashbook)}")
    print(f"Matched: {len(matched)}")
    print("\nUnmatched in bank statement (need investigation / journal):")
    for r in unmatched_bank:
        print(f"  {r['date']}  {r['amount']:>12,.2f}  {r['description']}")
    print("\nUnmatched in cashbook (timing differences / outstanding):")
    for r in unmatched_cash:
        print(f"  {r['date']}  {r['amount']:>12,.2f}  {r['description']}")

    bank_total = sum(r["amount"] for r in bank)
    cash_total = sum(r["amount"] for r in cashbook)
    print(f"\nBank total: {bank_total:,.2f} | Cashbook total: {cash_total:,.2f} "
          f"| Difference: {bank_total - cash_total:,.2f}")


if __name__ == "__main__":
    main()
