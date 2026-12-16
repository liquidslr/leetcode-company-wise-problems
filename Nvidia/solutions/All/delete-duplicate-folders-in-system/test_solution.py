"""Tests for Delete Duplicate Folders in System."""

from __future__ import annotations

from solution import delete_duplicate_folder_attempt_a, delete_duplicate_folder_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", delete_duplicate_folder_attempt_a),
    ("attempt_b", delete_duplicate_folder_attempt_b),
]


def _run(func):
    assert sorted(map(tuple, func(*([["a"],["c"],["d"],["a","b"],["c","b"],["d","a"]],)))) == sorted(map(tuple, [["d"],["d","a"]]))
    assert sorted(map(tuple, func(*([["a"],["c"],["a","b"],["c","b"],["a","b","x"],["a","b","x","y"],["w"],["w","y"]],)))) == sorted(map(tuple, [["c"],["c","b"],["a"],["a","b"]]))


def test_attempt_a():
    _run(IMPLEMENTATIONS[0][1])


def test_attempt_b():
    _run(IMPLEMENTATIONS[1][1])


if __name__ == "__main__":
    for name, func in IMPLEMENTATIONS:
        try:
            _run(func)
            print(f"[PASS] {name}")
        except NotImplementedError:
            print(f"[SKIP] {name}: not implemented")
        except AssertionError as exc:
            print(f"[FAIL] {name}: {exc}")
            raise
