"""Practice test scaffold: one completed example and short English checklists."""

from copy import deepcopy
from math import isclose
from practice_data import CHECKOUTS, CENTER, READINGS, PROFILE, WEIGHTS
from task_a_checkouts import repeated_loans_scan, repeated_loans_set
from task_b_center_routes import find_center_route, reconstruct_path
from task_c_reading_rank import rank_readings

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" after completing the relevant checks.


def test_a_empty():
    """Completed example: empty checkout records have no repeats."""
    assert repeated_loans_scan([]) == []
    assert repeated_loans_set([]) == []


def test_a_report():
    """Check ordered, unique reporting and unchanged checkout data."""

    # Keep an independent copy so we can verify the functions
    # Do not change the original records.
    original_checkouts = deepcopy(CHECKOUTS)
    expected = ["L20", "L10", "L30"]

    # Both methods should find the same repeated load IDs in first-repeat order.
    actual_scan = repeated_loans_scan(CHECKOUTS)
    print("EXPECTED:", expected)
    print("ACTUAL SCAN:", actual_scan)
    assert actual_scan == expected
    assert repeated_loans_set(CHECKOUTS) == expected

    # L20 occurs more than twice, but it should only be reported once.
    scan_result = repeated_loans_scan(CHECKOUTS)
    set_result = repeated_loans_set(CHECKOUTS)
    assert scan_result.count("L20") == 1
    assert set_result.count("L20") == 1


    # Records with equal item names but different loan IDs are not repeats.
    same_item_different_ids = [
        {"loan_id": "A1", "item": "Camera"},
        {"loan_id": "B1", "item": "Camera"}
    ]
    assert repeated_loans_scan(same_item_different_ids) == []
    assert repeated_loans_set(same_item_different_ids) == []

    # An all-unique input has no repeated IDs.
    unique_records = [
        {"loan_id": "A1", "item": "Camera"},
        {"loan_id": "B1", "item": "Microphone"},
        {"loan_id": "C1", "item": "Tripod"}
    ]
    assert repeated_loans_scan(unique_records) == []
    assert repeated_loans_set(unique_records) == []

    # Neither algorithm should modify the original checkout data.
    assert CHECKOUTS == original_checkouts

def test_b_routes():
    """Check exact routes, closure behavior and unchanged graph data."""
    original_center = deepcopy(CENTER)

    # Test 1: All rooms are open.
    route = find_center_route(CENTER, "Entry", "Studio")
    assert route == ["Entry", "Desk", "Passage", "Studio"]

    # Test 2: Passage is blocked, so BFS must use the alternative route.
    route = find_center_route(CENTER, "Entry", "Studio", ["Passage"])
    assert route == ["Entry", "Gallery", "Hall", "Studio"]

    # Test 3: Both approaches are blocked.
    route = find_center_route(CENTER, "Entry", "Studio", ["Passage", "Hall"])
    assert route is None

    # Test 4: Start and goal are the same.
    route = find_center_route(CENTER, "Entry", "Entry")
    assert route == ["Entry"]

    # Test 5: A blocked starting node cannot be used.
    route = find_center_route(CENTER, "Entry", "Entry", ["Entry"])
    assert route is None

    # Test 6: Test path reconstruction separately.
    parents = {"Entry": None, "Desk": "Entry", "Studio": "Desk"}
    original_parents = parents.copy()
    path = reconstruct_path(parents, "Studio")
    assert path == ["Entry", "Desk", "Studio"]
    
    # Reconstruct_path should not change the parent dictionary.
    assert parents == original_parents

    # The route search should not change the original graph.
    assert CENTER == original_center

def test_c_scores():
    """Check candidates, independent arithmetic, exact ties and limits."""
    # Keep independent copies so we can verify that the original inputs are not changed.
    original_resources = deepcopy(READINGS)
    original_profile = deepcopy(PROFILE)
    original_weights = deepcopy(WEIGHTS)

    # Test 1: The top two shoudl be P10 and P40
    top_two = rank_readings(READINGS, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in top_two] == ["P10", "P40"]

    # Test 2: Scores all candidates so we can check P30 independently.
    all_results = rank_readings(READINGS, PROFILE, WEIGHTS, len(READINGS))
    p30 = next(row for row in all_results if row["id"] == "P30")
    assert isclose(p30["score"], 0.75)
    assert p30["matched"] == ["beginner", "python"]
    assert p30["union_weight"] == 4

    # Test 3: P10 and P40 have equal scores.
    p10 = next(row for row in all_results if row["id"] == "P10")
    p40 = next(row for row in all_results if row["id"] == "P40")
    assert isclose(p10["score"], 1.0)
    assert isclose(p40["score"], 1.0)

    # Test 4: Reverse the source data. The ascending ID tie rule should still place P10 before P40.
    reversed_resources = list(reversed(READINGS))
    reversed_top_two = rank_readings(reversed_resources, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in reversed_top_two] == ["P10", "P40"]

    # Test 5: Asking for zero results returns an empty list. 
    assert rank_readings(READINGS, PROFILE, WEIGHTS, 0) == []

    # Test 6: The function shoudl not change its inputs.
    assert READINGS == original_resources
    assert PROFILE == original_profile
    assert WEIGHTS == original_weights

def main():
    """Run the selected task checks without calling unfinished tasks."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty()
        test_a_report()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes()
    if TEST_TASK in ("C", "ALL"):
        test_c_scores()
    print("Selected practice checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()

