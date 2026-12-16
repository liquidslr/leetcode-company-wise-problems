"""Tests for Dot Product of Two Sparse Vectors."""

from __future__ import annotations

from solution import SparseVectorAttemptA, SparseVectorAttemptB


IMPLEMENTATIONS = [
    ("attempt_a", SparseVectorAttemptA),
    ("attempt_b", SparseVectorAttemptB),
]


def _run(cls_impl):
    v1 = cls_impl([1,0,0,2,3])
    v2 = cls_impl([0,3,0,4,0])
    assert v1.dotProduct(v2) == 8
    v1 = cls_impl([0,1,0,0,0])
    v2 = cls_impl([0,0,0,0,2])
    assert v1.dotProduct(v2) == 0
    v1 = cls_impl([0,1,0,0,2,0,0])
    v2 = cls_impl([1,0,0,0,3,0,4])
    assert v1.dotProduct(v2) == 6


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
