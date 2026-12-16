# Replace Words

- **Difficulty:** Medium
- **LeetCode:** [Replace Words](https://leetcode.com/problems/replace-words)
- **Topics:** Array, Hash Table, String, Trie
- **Nvidia frequency (All):** 38.7

## Problem

Given a dictionary of root words and a sentence, replace every word in the sentence with its shortest root if that root is a prefix of the word. If a word has multiple matching roots, use the shortest one. Return the modified sentence.

## Examples

### Example 1

```text
Input: dictionary = ["cat","bat","rat"], sentence = "the cattle was rattled by the battery"
Output: "the cat was rat by the bat"
```

### Example 2

```text
Input: dictionary = ["a","b","c"], sentence = "aadsfasf absbs bbab cadsfafs"
Output: "a a b c"
```

## Constraints

- `1 <= dictionary.length <= 1000`
- `1 <= dictionary[i].length <= 100`
- `dictionary[i] consists of lowercase letters.`
- `1 <= sentence.length <= 10^6`
- `sentence consists of lowercase letters and spaces.`
- `Words in sentence are separated by a single space.`

## Notes

- Approach A (me):
- Approach B (colleague):
- Complexity:
- Edge cases:
