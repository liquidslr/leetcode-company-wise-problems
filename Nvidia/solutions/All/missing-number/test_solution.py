"""Tests for Missing Number."""

from __future__ import annotations

from solution import missing_number_attempt_a, missing_number_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", missing_number_attempt_a),
    ("attempt_b", missing_number_attempt_b),
]


def _run(func):
    assert func(*([3,0,1],)) == 2
    assert func(*([0,1],)) == 2
    assert func(*([9,6,4,2,3,5,7,0,1],)) == 8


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
