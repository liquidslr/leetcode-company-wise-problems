"""Tests for Task Scheduler II."""

from __future__ import annotations

from solution import task_scheduler_ii_attempt_a, task_scheduler_ii_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", task_scheduler_ii_attempt_a),
    ("attempt_b", task_scheduler_ii_attempt_b),
]


def _run(func):
    assert func(*([1,2,1,2,3,1], 3)) == 9
    assert func(*([5,8,8,5], 2)) == 6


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
