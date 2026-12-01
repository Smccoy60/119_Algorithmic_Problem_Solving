"""Unfinished generic test prompts for whichever AL06 application you choose."""

from copy import deepcopy
from main import CHOICE, recursive_total, iterative_total
from scenario_data import SCENARIOS, make_entry, make_group


def assignment_checks():
    """Check totals, nested cases, invalid data, and unchanged input."""
    scenario = SCENARIOS[CHOICE]
    included_status = scenario["included_status"]

    #1 Test - Check the supplied fundraiser data.  The expected received donation total is 80.
    expected_total = 80
    assert recursive_total(
        scenario["data"], included_status
    ) == expected_total

    assert iterative_total(
        scenario["data"], included_status
    ) == expected_total

    #2 Test - A received donation should be included.
    included_entry = make_entry("Received donation", 20, "received")
    assert recursive_total(
        included_entry, included_status
    ) == 20
    assert iterative_total(
        included_entry, included_status
    ) == 20

    #3 Test - A pledged donation should be excluded.
    excluded_entry = make_entry("Pledged donation", 20, "pledged")
    assert recursive_total(
        excluded_entry, included_status
    ) == 0
    assert iterative_total(
        excluded_entry, included_status
    ) == 0

    #4 Test - A received donation with an amount of zero is valid.
    zero_entry = make_entry("Zero donation", 0, "received")
    assert recursive_total(
        zero_entry, included_status
    ) == 0
    assert iterative_total(
        zero_entry, included_status
    ) == 0

    #5 Test - An empty group should total zero.
    empty_group = make_group("Empty group", [])
    assert recursive_total(
        empty_group, included_status
    ) == 0
    assert iterative_total(
        empty_group, included_status
    ) == 0

    #6 Test - Only received donations should count.
    flat_group = make_group("Flat group", [
        make_entry("Donation A", 10, "received"),
        make_entry("Donation B", 15, "pledged"),
        make_entry("Donation C", 20, "received"),
    ])
    assert recursive_total(
        flat_group, included_status
    ) == 30
    assert iterative_total(
        flat_group, included_status
    ) == 30

    #7 Test - Nested groups should sum correctly. Expected: 10 + 20 + 5 = 35.
    nested_group = make_group("Main group", [
        make_entry("Donation A", 10, "received"),
        make_group("Team", [
            make_entry("Donation B", 20, "received"),
            make_entry("Pledge A", 50, "pledged"),
            make_group("Smaller team", 
                       [make_entry("Donation C", 5, "received"),
                        make_entry("Pledge B", 25, "pledged")
                       ])
        ])
    ])
    assert recursive_total(
        nested_group, included_status
    ) == 35
    assert iterative_total(
        nested_group, included_status
    ) == 35

    #8 Test - Test an additional containing group. 
    containing_group = make_group("Outer group", [nested_group])
    assert recursive_total(
        containing_group, included_status
    ) == 35
    assert iterative_total(
        containing_group, included_status
    ) == 35

    #9 Test - Equal amounts with different statuses. Only the received amount should count.
    equal_amounts = make_group("Equal amounts", [
        make_entry("Received", 25, "received"),
        make_entry("Pledged", 25, "pledged"),
    ])
    assert recursive_total(
        equal_amounts, included_status
    ) == 25
    assert iterative_total(
        equal_amounts, included_status
    ) == 25

    #10 Test - A group with no matching statuses should total zero.
    no_matches = make_group("No received donations", [
        make_entry("Pledge A", 10, "pledged"),
        make_entry("Pledge B", 30, "pledged"),
    ])
    assert recursive_total(
        no_matches, included_status
    ) == 0
    assert iterative_total(
        no_matches, included_status
    ) == 0

    #11 Test - Make sure neither algorithm changes the source data.
    original_data = deepcopy(scenario["data"])
    recursive_total(scenario["data"], included_status)
    iterative_total(scenario["data"], included_status)
    assert scenario["data"] == original_data

    #12 Test - Invalid data should raise ValueError. 
    invalid_entry = {
        "type": "entry",
        "name": "Invalid donation",
        "amount": -5,
        "status": "received",
    }
    try:
        recursive_total(invalid_entry, included_status)
        assert False, ("recursive_total should raise ValueError")
    except ValueError: 
        pass

    try:
        iterative_total(invalid_entry, included_status)
        assert False, ("iterative_total should raise ValueError")
    except ValueError:
        pass

    #13 Test - Even an excluded entry must be validated. 
    invalid_excluded_entry = {
        "type": "entry",
        "name": "Invalid pledge",
        "amount": -10,
        "status": "pledged",
    }
    try:
        recursive_total(invalid_excluded_entry, included_status)
        assert False, ("recursive_total should validate excluded entries")
    except ValueError:
        pass

    try:
        iterative_total(invalid_excluded_entry, included_status)
        assert False, ("iterative_total should validate excluded entries")
    except ValueError:
        pass

    #14 Test - Boolean amounts must be rejected
    boolean_entry = {
        "type": "entry",
        "name": "Boolean donation",
        "amount": True,
        "status": "received",
    }

    for total_function in [recursive_total, iterative_total]:
        try:
            total_function(boolean_entry, included_status)
            assert False, "Boolean amount should raise ValueError"
        except ValueError:
            pass

    #15 Test - Fractional amounts must be rejected
    fractional_entry = {
        "type": "entry",
        "name": "Fractional donation",
        "amount": 12.5,
        "status": "received",
    }

    for total_function in [recursive_total, iterative_total]:
        try:
            total_function(fractional_entry, included_status)
            assert False, "Fractional amount should raise ValueError"
        except ValueError:
            pass

    #16 Test - Missing amounts must be rejected
    missing_amount_entry = {
        "type": "entry",
        "name": "Missing amount donation",
        "status": "received",
    }

    for total_function in [recursive_total, iterative_total]:
        try:
            total_function(missing_amount_entry, included_status)
            assert False, "Missing amount should raise ValueError"
        except ValueError:
            pass

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without -O so assertions remain enabled.")
    assignment_checks()
    print("AL06 checks passed.")
