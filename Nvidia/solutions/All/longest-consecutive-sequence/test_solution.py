"""Tests for Longest Consecutive Sequence."""

from __future__ import annotations

from solution import longest_consecutive_attempt_a, longest_consecutive_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", longest_consecutive_attempt_a),
    ("attempt_b", longest_consecutive_attempt_b),
]


def _run(func):
    assert func(*([100,4,200,1,3,2],)) == 4
    assert func(*([0,3,7,2,5,8,4,6,0,1],)) == 9
    assert func(*([],)) == 0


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
