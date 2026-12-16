"""Tests for Insert Delete GetRandom O(1)."""

from __future__ import annotations

from solution import RandomizedSetAttemptA, RandomizedSetAttemptB


IMPLEMENTATIONS = [
    ("attempt_a", RandomizedSetAttemptA),
    ("attempt_b", RandomizedSetAttemptB),
]


def _run(cls_impl):
    ops = ['RandomizedSet', 'insert', 'remove', 'insert', 'getRandom', 'remove', 'insert', 'getRandom']
    args = [[], [1], [2], [2], [], [1], [2], []]
    expected = [None, True, False, True, 2, True, False, 2]
    obj = None
    results = []
    for op, arg in zip(ops, args):
        if op == 'RandomizedSet':
            obj = cls_impl(*arg)
            results.append(None)
        else:
            results.append(getattr(obj, op)(*arg))
    random_positions = [4]
    random_pool = [1, 2]
    for i, (got, exp) in enumerate(zip(results, expected)):
        if i in random_positions:
            assert got in random_pool, (i, got, random_pool)
        else:
            assert got == exp, (i, got, exp)


def test_attempt_a():
    _run(IMPLEMENTATIONS[0][1])


def test_attempt_b():
    _run(IMPLEMENTATIONS[1][1])


if __name__ == "__main__":
    for name, cls_impl in IMPLEMENTATIONS:
        try:
            _run(cls_impl)
            print(f"[PASS] {name}")
        except NotImplementedError:
            print(f"[SKIP] {name}: not implemented")
        except AssertionError as exc:
            print(f"[FAIL] {name}: {exc}")
            raise
