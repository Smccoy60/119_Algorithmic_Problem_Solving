"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy
from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []
    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)
    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""

    # Test 2: First-report order
    records = [
        {"badge_id": "A", "name": "One"},
        {"badge_id": "B", "name": "Two"},
        {"badge_id": "B", "name": "Two"},
        {"badge_id": "A", "name": "One"},
    ]
    expected = ["B", "A"]

    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected

    # Test 3: Badge ID defines identity, not name
    records = [
        {"badge_id": "A", "name": "Same Name"},
        {"badge_id": "B", "name": "Same Name"},
        {"badge_id": "A", "name": "Different Name"}
    ]
    expected = ["A"]

    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected

    # Test 4: A badge appearing three times is reported only once
    records = [
        {"badge_id": "A", "name": "One"},
        {"badge_id": "A", "name": "One"},
        {"badge_id": "A", "name": "One"},
    ]
    expected = ["A"]

    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected

    # Test 5: All unique badges produce no duplicate report
    records = [
        {"badge_id": "A", "name": "One"},
        {"badge_id": "B", "name": "Two"},
        {"badge_id": "C", "name": "Three"},
    ]
    expected = []

    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected

    # Test 6: Source records remain unchanged
    records = [
        {"badge_id": "A", "name": "One"},
        {"badge_id": "A", "name": "one"},
        {"badge_id": "B", "name": "Two"},
    ]
    original = deepcopy(records)

    duplicate_badges_scan(records)
    assert records == original

    duplicate_badges_set(records)
    assert records == original


def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""

    # Test 1: Normal route uses the fewest connections
    path = find_route(GRAPH, "Welcome", "Pickup")
    expected = ["Welcome", "Reception", "Shortcut", "Pickup"]
    assert path == expected

    # Test 2: Blocking Shortcut causes a valid reroute
    path = find_route(GRAPH, "Welcome", "Pickup", ["Shortcut"])
    expected =["Welcome", "Reception", "Hall", "Storage", "Pickup"]
    assert path == expected
    assert "Shortcut" not in path

    # Test 3: Blocking both pickup access areas makes the goal unreachable
    path = find_route(GRAPH, "Welcome", "Pickup", ["Shortcut", "Storage"])
    assert path is None

def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""

    # Test 1: Start and goal are the same
    path = find_route(GRAPH, "Welcome", "Welcome")
    assert path == ["Welcome"]

    # Test 2: A blocked start cannot produce a route
    path = find_route(GRAPH, "Welcome", "Pickup", ["Welcome"])
    assert path is None

    # Test 3: A blocked goal cannot produce a route
    path = find_route(GRAPH, "Welcome", "Pickup", ["Pickup"])
    assert path is None

    # Test 4: Consecutive locations in the returned path are valid connections
    path = find_route(GRAPH, "Welcome", "Pickup")

    for current, next_node in zip(path, path[1:]):
        assert next_node in GRAPH[current]

    # Test 5: The source graph remains unchanged
    original_graph = deepcopy(GRAPH)

    find_route(GRAPH, "Welcome", "Pickup")
    find_route(GRAPH, "Welcome", "Pickup", ["Shortcut"])

    assert GRAPH == original_graph


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""

    # Test 1: Strong candidates late in the list are still considered
    results = rank_support(RESOURCES, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in results] == ["H01", "H03"]

    # Test 2: Score is independently calculated from the weighted union
    results = rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES))
    h04 = next(row for row in results if row["id"] == "H04")

    # H04 matches urgent:
    # numerator = 3
    # union = account (1) + urgent (3) + device (1) = 5
    # expected score = 3 / 5 = 0.6
    expected_score = 3 / 5
    assert abs(h04["score"] - expected_score) < 1e-9

    # Test 3: Exact score ties are ordered by ascending ID
    tie_resources = [
        {"id": "H20", "title": "Second", "tags": ["account"]},
        {"id": "H10", "title": "First", "tags": ["account"]},
    ]

    results = rank_support(tie_resources, {"account"}, {}, 2,)
    assert [row["id"] for row in results] == ["H10", "H20"]

    # Test 4: Tie ordering stays the same when source order is reversed
    reversed_resources = list(reversed(tie_resources))

    results = rank_support(reversed_resources, {"account"}, {}, 2)
    assert [row["id"] for row in results] == ["H10", "H20"]


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""

    # Test 1: k = 0 returns no results
    results = rank_support(RESOURCES, PROFILE, WEIGHTS, 0)
    assert results == []

    # Test 2: k larger than the catalog returns all available reources
    results = rank_support(RESOURCES, PROFILE, WEIGHTS, 100)
    assert len(results) == len(RESOURCES)

    # Test 3: Empty resource catalog returns no results
    results = rank_support([], PROFILE, WEIGHTS, 3)
    assert results == []

    # Test 4: Missing and None tags are treated as empty
    missing_tag_resources = [
        {"id": "A", "title": "Missing tags"},
        {"id": "B", "title": "None tags", "tags": None},
    ]

    results = rank_support(missing_tag_resources, {"account"}, {}, 2)
    assert len(results) == 2
    assert all(row["score"] == 0.0 for row in results)

    # Test 5: Duplicate resource tags count only once
    duplicate_tag_resouces = [
        {
            "id": "A", 
            "title": "Duplicate tags", 
            "tags": ["account", "account", "urgent"]
        }
    ]

    results = rank_support(
        duplicate_tag_resouces,
        {"account", "urgent"},
        {"urgent": 3},
        1,
    )

    assert results[0]["score"] == 1.0
    assert results[0]["matched"] == ["account", "urgent"]

    # Test 6: Zero demoniator produces a score of 0.0
    zero_weight_resources = [
        {"id": "A", "title": "Zero weight", "tags": ["account"]}
    ]

    results = rank_support(
        zero_weight_resources,
        {"account"},
        {"account": 0},
        1,
    )

    assert results[0]["score"] == 0.0

    # Test 7: Source inputs remain unchanged
    resources_copy = deepcopy(RESOURCES)
    profile_copy = deepcopy(PROFILE)
    weights_copy = deepcopy(WEIGHTS)

    rank_support(RESOURCES, PROFILE, WEIGHTS, 3)

    assert RESOURCES == resources_copy
    assert PROFILE == profile_copy
    assert WEIGHTS == weights_copy

def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()
