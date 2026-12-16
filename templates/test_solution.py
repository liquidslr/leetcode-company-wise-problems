"""Tests for <Problem Title>."""

from __future__ import annotations

from solution import solve_attempt_a, solve_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", solve_attempt_a),
    ("attempt_b", solve_attempt_b),
]


def _run(func):
    # TODO: replace with real test cases
    assert func(...) == ...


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
