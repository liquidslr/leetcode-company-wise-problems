"""Tests for Binary Subarrays With Sum."""

from __future__ import annotations

from solution import num_subarrays_with_sum_attempt_a, num_subarrays_with_sum_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", num_subarrays_with_sum_attempt_a),
    ("attempt_b", num_subarrays_with_sum_attempt_b),
]


def _run(func):
    assert func(*([1,0,1,0,1], 2)) == 4
    assert func(*([0,0,0,0,0], 0)) == 15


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
