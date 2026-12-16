"""Tests for Subarray Sum Equals K."""

from __future__ import annotations

from solution import subarray_sum_attempt_a, subarray_sum_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", subarray_sum_attempt_a),
    ("attempt_b", subarray_sum_attempt_b),
]


def _run(func):
    assert func(*([1,1,1], 2)) == 2
    assert func(*([1,2,3], 3)) == 2
    assert func(*([1,-1,0], 0)) == 3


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
