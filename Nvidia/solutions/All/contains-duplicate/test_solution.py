"""Tests for Contains Duplicate."""

from __future__ import annotations

from solution import contains_duplicate_attempt_a, contains_duplicate_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", contains_duplicate_attempt_a),
    ("attempt_b", contains_duplicate_attempt_b),
]


def _run(func):
    assert func(*([1,2,3,1],)) == True
    assert func(*([1,2,3,4],)) == False
    assert func(*([1,1,1,3,3,4,3,2,4,2],)) == True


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
