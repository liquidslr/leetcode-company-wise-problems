"""Tests for Design Memory Allocator."""

from __future__ import annotations

from solution import AllocatorAttemptA, AllocatorAttemptB


IMPLEMENTATIONS = [
    ("attempt_a", AllocatorAttemptA),
    ("attempt_b", AllocatorAttemptB),
]


def _run(cls_impl):
    ops = ['Allocator', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'freeMemory']
    args = [[10], [1, 1], [1, 2], [1, 3], [2], [3, 4], [1, 1], [1, 1], [1], [10, 2], [7]]
    expected = [None, 0, 1, 2, 1, 3, 1, 6, 3, -1, 0]
    obj = None
    results = []
    for op, arg in zip(ops, args):
        if op == 'Allocator':
            obj = cls_impl(*arg)
            results.append(None)
        else:
            results.append(getattr(obj, op)(*arg))
    assert results == expected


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
