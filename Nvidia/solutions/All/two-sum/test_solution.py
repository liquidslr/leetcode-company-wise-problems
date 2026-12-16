"""Tests for Two Sum."""

from __future__ import annotations

from solution import two_sum_attempt_a, two_sum_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", two_sum_attempt_a),
    ("attempt_b", two_sum_attempt_b),
]


def _run(func):
    assert sorted(func(*([2,7,11,15], 9))) == sorted([0,1])
    assert sorted(func(*([3,2,4], 6))) == sorted([1,2])
    assert sorted(func(*([3,3], 6))) == sorted([0,1])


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
