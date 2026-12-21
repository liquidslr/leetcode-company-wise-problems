"""
First Missing Positive (Hard).

LeetCode: https://leetcode.com/problems/first-missing-positive
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
def first_missing_positive_attempt_a(nums: list[int]) -> int:
    """Solve First Missing Positive (Attempt A)."""
    nums.sort()
    missing = 1
    for num in nums:
        if num>0 and missing == num:
            missing+=1
    return missing



# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
def first_missing_positive_attempt_b(nums: list[int]) -> int:
    """Solve First Missing Positive (Attempt B)."""
    # TODO: implement
    raise NotImplementedError


# Default export used by tests (switch when ready).
solve = first_missing_positive_attempt_a
