# Delete Duplicate Folders in System

- **Difficulty:** Hard
- **LeetCode:** [Delete Duplicate Folders in System](https://leetcode.com/problems/delete-duplicate-folders-in-system)
- **Topics:** Array, Hash Table, String, Depth-First Search, Trie, Sorting, Hash Function
- **Nvidia frequency (All):** 38.7

## Problem

Given `paths` describing folder paths in a file system, identify folders whose subfolder structures are identical (same subfolder names and same nested structures), mark both the folders and all their subfolders for deletion, and return the remaining paths after deletion. The order of returned paths does not matter.

## Examples

### Example 1

```text
Input: paths = [["a"],["c"],["d"],["a","b"],["c","b"],["d","a"]]
Output: [["d"],["d","a"]]
Explanation: Folders /a/b and /c/b have identical empty structure; both are deleted.
```

### Example 2

```text
Input: paths = [["a"],["c"],["a","b"],["c","b"],["a","b","x"],["a","b","x","y"],["w"],["w","y"]]
Output: [["c"],["c","b"],["a"],["a","b"]]
```

## Constraints

- `1 <= paths.length <= 2 * 10^4`
- `1 <= paths[i].length <= 500`
- `1 <= paths[i][j].length <= 10`
- `1 <= sum paths[i][j].length <= 2 * 10^5`
- `path[i][j] consists of lowercase English letters.`
- `No two paths lead to the same folder.`

## Notes

- Approach A (me):
- Approach B (colleague):
- Complexity:
- Edge cases:
