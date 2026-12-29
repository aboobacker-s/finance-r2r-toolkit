"""Balanced journal entry builder for common month-end postings.

Every entry is checked: total debits must equal total credits,
otherwise the entry is rejected before posting to the GL.
"""


class JournalEntry:
    def __init__(self, date, narration):
        self.date = date
        self.narration = narration
        self.lines = []  # (account, debit, credit)

    def debit(self, account, amount):
        self.lines.append((account, amount, 0.0))
        return self

    def credit(self, account, amount):
        self.lines.append((account, 0.0, amount))
        return self

    def validate(self):
        dr = sum(l[1] for l in self.lines)
        cr = sum(l[2] for l in self.lines)
        if abs(dr - cr) > 0.01:
            raise ValueError(f"Entry not balanced: Dr {dr:,.2f} != Cr {cr:,.2f}")
        return True

    def show(self):
        self.validate()
        print(f"\n{self.date}  {self.narration}")
        for account, dr, cr in self.lines:
            print(f"  {account:<35} Dr {dr:>12,.2f}   Cr {cr:>12,.2f}")


def month_end_examples():
    # 1. Accrue electricity expense not yet invoiced
    JournalEntry("2026-12-31", "Accrual for December electricity").debit(
        "Electricity Expense", 45000).credit("Accrued Expenses", 45000).show()

    # 2. Release one month of prepaid insurance (120,000 / 12)
    JournalEntry("2026-12-31", "Prepaid insurance released - Dec").debit(
        "Insurance Expense", 10000).credit("Prepaid Insurance", 10000).show()

    # 3. Depreciation for the month
    JournalEntry("2026-12-31", "Monthly depreciation - plant & machinery").debit(
        "Depreciation Expense", 25000).credit(
        "Accumulated Depreciation", 25000).show()

    # 4. Bank charges seen in statement, not yet in cashbook
    JournalEntry("2026-12-31", "Bank charges as per statement").debit(
        "Bank Charges", 1180).credit("Bank Account", 1180).show()


if __name__ == "__main__":
    month_end_examples()
    print("\nAll entries balanced and ready to post.")
