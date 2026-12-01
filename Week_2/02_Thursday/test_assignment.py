"""Optional unfinished test scaffold; students choose expected lookup answers."""

import io
from contextlib import redirect_stdout

from main import scan_lookup, build_index, indexed_lookup, main as catalog_main
from catalog_data import BOOKS, validate_book_ids


def assignment_checks():
    """Run focused checks based on AL02's lookup contracts."""
    validate_book_ids(BOOKS)

    index = build_index(BOOKS)
    expected_first = BOOKS[0]
    expected_last = BOOKS[-1]

    #First Record
    assert scan_lookup(BOOKS, "B1") == expected_first
    assert indexed_lookup(index, "B1") == expected_first

    #Last Record
    assert scan_lookup(BOOKS, "B4") == expected_last
    assert indexed_lookup(index, "B4") == expected_last

    #Missing Record
    assert scan_lookup(BOOKS, "B99") is None
    assert indexed_lookup(index, "B99") is None

    #Empty Input
    assert scan_lookup([], "B1") is None
    empty_index = build_index([])
    assert indexed_lookup(empty_index, "B1") is None

    # Repeated Requests
    assert scan_lookup(BOOKS, "B1") == expected_first
    assert scan_lookup(BOOKS, "B1") == expected_first
    assert indexed_lookup(index, "B1") == expected_first
    assert indexed_lookup(index, "B1") == expected_first

    # Retained Request Order
    request_order = ["B4", "B1"]
    results = [scan_lookup(BOOKS, book_id) for book_id in request_order]
    assert results[0] == expected_last
    assert results[1] == expected_first

    # Unchanged Records
    original_books = BOOKS.copy()
    scan_lookup(BOOKS, "B1")
    build_index(BOOKS)
    assert BOOKS == original_books

    # Duplicate ID Rejection
    duplicate_books = [
        {"id": "B1"},
        {"id": "B1"}
    ]
    try:
        validate_book_ids(duplicate_books)
        assert False
    except ValueError:
        pass

def output_checks():

    output = io.StringIO()
    with redirect_stdout(output):
        catalog_main()
    printed_output = output.getvalue()

    # Verify B1 includes ID, title, and author
    assert "Scan Found: B1 - The Time Machine by H. G. Wells" in printed_output

    # Verify B4 includes ID, title, and author
    assert "Scan Found: B4 - The Secret Garden by Frances Hodgson Burnett" in printed_output

    # Verify a missing book displays None
    assert "Scan Found: None" in printed_output

def main():
    """Reject unfinished or disabled tests before reporting success."""
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    assignment_checks()
    output_checks()
    print("Assignment checks passed.")


if __name__ == "__main__":
    main()
