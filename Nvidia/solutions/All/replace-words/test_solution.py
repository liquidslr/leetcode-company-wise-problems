"""Tests for Replace Words."""

from __future__ import annotations

from solution import replace_words_attempt_a, replace_words_attempt_b


IMPLEMENTATIONS = [
    ("attempt_a", replace_words_attempt_a),
    ("attempt_b", replace_words_attempt_b),
]


def _run(func):
    assert func(*(["cat","bat","rat"], "the cattle was rattled by the battery")) == "the cat was rat by the bat"
    assert func(*(["a","b","c"], "aadsfasf absbs bbab cadsfafs")) == "a a b c"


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
