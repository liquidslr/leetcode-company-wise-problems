"""Tests for First Missing Positive."""

from __future__ import annotations

from solution import first_missing_positive_attempt_a, first_missing_positive_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", first_missing_positive_attempt_a),
    ("attempt_b", first_missing_positive_attempt_b),
]


def _run(func):
    assert func(*([1,2,0],)) == 3
    assert func(*([3,4,-1,1],)) == 2
    assert func(*([7,8,9,11,12],)) == 1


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
