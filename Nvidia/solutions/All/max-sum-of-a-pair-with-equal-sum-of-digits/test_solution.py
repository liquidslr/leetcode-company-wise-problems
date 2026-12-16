"""Tests for Max Sum of a Pair With Equal Sum of Digits."""

from __future__ import annotations

from solution import maximum_sum_attempt_a, maximum_sum_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", maximum_sum_attempt_a),
    ("attempt_b", maximum_sum_attempt_b),
]


def _run(func):
    assert func(*([18,43,36,13,7],)) == 54
    assert func(*([10,12,19,14],)) == -1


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
