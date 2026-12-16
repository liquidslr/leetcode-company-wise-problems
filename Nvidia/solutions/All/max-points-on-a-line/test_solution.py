"""Tests for Max Points on a Line."""

from __future__ import annotations

from solution import max_points_attempt_a, max_points_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", max_points_attempt_a),
    ("attempt_b", max_points_attempt_b),
]


def _run(func):
    assert func(*([[1,1],[2,2],[3,3]],)) == 3
    assert func(*([[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]],)) == 4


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
