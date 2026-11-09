"""Optional generic English-first scaffold for any one AL06 application."""

from scenario_data import SCENARIOS
from record_support import validate_node
from record_display import show_records, show_results

CHOICE = "fundraiser"


# MONDAY — Decide what contributes, then follow the nested structure.

def recursive_total(node, included_status):
    """Recursively total entry amounts that have teh included status."""
    validate_node(node)

    if node["type"] == "entry":
        if node["status"] == included_status:
            return node["amount"]
        return 0

    total = 0
    for child in node["items"]:
        total += recursive_total(child, included_status)
    return total
    
def iterative_total(node, included_status):
    """Total matching entries by managing pending records with a list stack."""
    pending = [node]
    total = 0

    while pending:
        current = pending.pop()
        validate_node(current)
        if current["type"] == "entry":
            if current["status"] == included_status:
                total += current["amount"]

        else:
            for child in current["items"]:
                pending.append(child)
    return total

def main():
    """Display the fundraiser records and results from both algorithms."""
    scenario = SCENARIOS[CHOICE]

    show_records(scenario["data"], scenario["unit"])

    recursive_result = recursive_total(
        scenario["data"],
        scenario["included_status"]
    )

    iterative_result = iterative_total(
        scenario["data"],
        scenario["included_status"]
    )

    show_results(
        scenario,
        recursive_result,
        iterative_result
    )

if __name__ == "__main__":
    main()
