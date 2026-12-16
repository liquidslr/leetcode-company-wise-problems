"""Tests for Group Anagrams."""

from __future__ import annotations

from solution import group_anagrams_attempt_a, group_anagrams_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", group_anagrams_attempt_a),
    ("attempt_b", group_anagrams_attempt_b),
]


def _normalize(groups):
    return sorted(tuple(sorted(g)) for g in groups)


def _run(func):
    assert _normalize(func(*(["eat","tea","tan","ate","nat","bat"],))) == _normalize([["bat"],["nat","tan"],["ate","eat","tea"]])
    assert _normalize(func(*([""],))) == _normalize([[""]])
    assert _normalize(func(*(["a"],))) == _normalize([["a"]])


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
