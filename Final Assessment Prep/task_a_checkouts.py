"""Practice A: implement direct-comparison and set-supported checkout reports."""

from practice_data import CHECKOUTS
from show_results import show_duplicates


def repeated_loans_scan(records):
    """Report repeated loan IDs once, in first-repeat order, using earlier records."""
    repeated = []

    for current_position in range(len(records)):
        current_id = records[current_position]["loan_id"]

        for earlier_position in range(current_position):
            earlier_id = records[earlier_position]["loan_id"]
            
            if current_id == earlier_id:
                if current_id not in repeated:
                    repeated.append(current_id)
                break

    return repeated


def repeated_loans_set(records):
    """Return the same ordered repeat report using stored set membership."""
    seen = set()

    already_reported = set()
    repeated = []

    for record in records:
        loan_id = record["loan_id"]

        if loan_id in seen and loan_id not in already_reported:
                repeated.append(loan_id)
                already_reported.add(loan_id)
            
        seen.add(loan_id)

    return repeated


def main():
    """Show both student-completed checkout reports."""
    show_duplicates("CHECKOUT REVIEW - DIRECT COMPARISON", repeated_loans_scan(CHECKOUTS))
    show_duplicates("CHECKOUT REVIEW - YOUR SET METHOD", repeated_loans_set(CHECKOUTS))


if __name__ == "__main__":
    main()

