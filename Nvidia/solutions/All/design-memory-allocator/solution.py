"""
Design Memory Allocator (Medium).

LeetCode: https://leetcode.com/problems/design-memory-allocator
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
class AllocatorAttemptA:
    def __init__(self, n: int):
        """Initialize an allocator with n memory units."""
        # TODO: implement
        raise NotImplementedError

    def allocate(self, size: int, mID: int) -> int:
        """Allocate size units with mID; return start index or -1."""
        # TODO: implement
        raise NotImplementedError

    def freeMemory(self, mID: int) -> int:
        """Free all units with mID; return number of units freed."""
        # TODO: implement
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
class AllocatorAttemptB:
    def __init__(self, n: int):
        """Initialize an allocator with n memory units."""
        # TODO: implement
        raise NotImplementedError

    def allocate(self, size: int, mID: int) -> int:
        """Allocate size units with mID; return start index or -1."""
        # TODO: implement
        raise NotImplementedError

    def freeMemory(self, mID: int) -> int:
        """Free all units with mID; return number of units freed."""
        # TODO: implement
        raise NotImplementedError


# Default export used by tests (switch when ready).
Allocator = AllocatorAttemptA
