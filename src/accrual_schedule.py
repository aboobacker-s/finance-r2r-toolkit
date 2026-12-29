"""Accrual and prepayment schedules for month-end close.

- Accrual: expense recognised monthly before the invoice arrives.
- Prepayment: amount paid upfront, released to expense monthly.
"""


def accrual_schedule(monthly_amount, months):
    print(f"\nAccrual schedule: {monthly_amount:,.2f} per month x {months} months")
    balance = 0.0
    for m in range(1, months + 1):
        balance += monthly_amount
        print(f"  Month {m}: expense {monthly_amount:,.2f} | "
              f"accrued liability balance {balance:,.2f}")
    print(f"  On invoice receipt: Dr Accrued Expenses {balance:,.2f} / "
          f"Cr Accounts Payable {balance:,.2f}")


def prepayment_schedule(total_paid, months):
    monthly = total_paid / months
    print(f"\nPrepayment schedule: {total_paid:,.2f} paid upfront, "
          f"released over {months} months ({monthly:,.2f}/month)")
    balance = total_paid
    for m in range(1, months + 1):
        balance -= monthly
        print(f"  Month {m}: expense {monthly:,.2f} | "
              f"prepaid balance remaining {balance:,.2f}")


if __name__ == "__main__":
    accrual_schedule(45000, 3)        # e.g. quarterly utility billing
    prepayment_schedule(120000, 12)   # e.g. annual insurance premium
