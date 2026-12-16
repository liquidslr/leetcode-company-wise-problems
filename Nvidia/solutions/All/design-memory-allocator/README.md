# Design Memory Allocator

- **Difficulty:** Medium
- **LeetCode:** [Design Memory Allocator](https://leetcode.com/problems/design-memory-allocator)
- **Topics:** Array, Hash Table, Design, Simulation
- **Nvidia frequency (All):** 38.7

## Problem

Implement an `Allocator` for a memory array of size `n` (all initially free). `allocate(size, mID)` finds the leftmost contiguous block of `size` free units, marks them with `mID`, and returns the start index (or `-1`). `freeMemory(mID)` frees all units with `mID` and returns the number of units freed.

## Examples

### Example 1

```text
Input: ["Allocator","allocate","allocate","allocate","freeMemory","allocate","allocate","allocate","freeMemory","allocate","freeMemory"]
[[10],[1,1],[1,2],[1,3],[2],[3,4],[1,1],[1,1],[1],[10,2],[7]]
Output: [null,0,1,2,1,3,1,6,3,-1,0]
```

## Constraints

- `1 <= n, size, mID <= 1000`
- `At most 1000 calls to allocate and freeMemory.`

## Notes

- Approach A (me):
- Approach B (colleague):
- Complexity:
- Edge cases:
