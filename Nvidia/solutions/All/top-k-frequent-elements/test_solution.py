"""Tests for Top K Frequent Elements."""

from __future__ import annotations

from solution import top_k_frequent_attempt_a, top_k_frequent_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", top_k_frequent_attempt_a),
    ("attempt_b", top_k_frequent_attempt_b),
]


def _run(func):
    assert sorted(func(*([1,1,1,2,2,3], 2))) == sorted([1,2])
    assert sorted(func(*([1], 1))) == sorted([1])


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
