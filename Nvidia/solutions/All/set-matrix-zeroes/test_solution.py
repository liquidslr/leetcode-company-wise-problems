"""Tests for Set Matrix Zeroes."""

from __future__ import annotations

from solution import set_zeroes_attempt_a, set_zeroes_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", set_zeroes_attempt_a),
    ("attempt_b", set_zeroes_attempt_b),
]


def _run(func):
    data = ([[1,1,1],[1,0,1],[1,1,1]],)[0]
    func(data)
    assert data == [[1,0,1],[0,0,0],[1,0,1]]
    data = ([[0,1,2,0],[3,4,5,2],[1,3,1,5]],)[0]
    func(data)
    assert data == [[0,0,0,0],[0,4,5,0],[0,3,1,0]]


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
