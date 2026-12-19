"""
Dot Product of Two Sparse Vectors (Medium).

LeetCode: https://leetcode.com/problems/dot-product-of-two-sparse-vectors
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
class SparseVectorAttemptA:
    def __init__(self, nums: list[int]):
        """Store the sparse representation of nums."""
        self.nonzero = {}
        for i, value in enumerate(nums):
            if nums[i]!=0:
                self.nunzero[i] = value
            
        
    def dotProduct(self, vec: 'SparseVector') -> int:
        """Return the dot product between this vector and vec."""
        res = 0
        for i, value in self.nonzero.items():
            if i in vec.nonzero:
                res+=self.nonzero[i] * vec.nonzero[i]
        return res
            


# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
class SparseVectorAttemptB:
    def __init__(self, nums: list[int]):
        """Store the sparse representation of nums."""
        # TODO: implement
        raise NotImplementedError

    def dotProduct(self, vec: 'SparseVector') -> int:
        """Return the dot product between this vector and vec."""
        # TODO: implement
        raise NotImplementedError


# Default export used by tests (switch when ready).
SparseVector = SparseVectorAttemptA
