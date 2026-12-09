# Longest Common Prefix

## Problem
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

## Approach: Prefix Reduction

1. Start by assuming the first string is the longest common prefix.
2. Iterate through the remaining strings.
3. Check whether each string starts with the current prefix using `startswith()`.
4. If it does not match, remove the last character from the prefix.
5. Repeat until a common prefix is found.
6. Return the final common prefix.

## Python Solution

```python
class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]

        for i in range(1, len(strs)):
            while not strs[i].startswith(prefix):
                prefix = prefix[:-1]

            if prefix == " ":
                return " "

        return prefix
```

## Complexity Analysis

- **Time Complexity:** O(n × m), where n is the number of strings and m is the maximum length of a string.
- **Space Complexity:** O(m) for storing the prefix.

## Example

**Input:**
```python
strs = ["flower", "flow", "flight"]
```

**Output:**
```python
"fl"
```

**Explanation:**

- Initially, the prefix is `"flower"`.
- Compare it with `"flow"` and reduce it to `"flow"`.
- Compare `"flow"` with `"flight"` and reduce it to `"fl"`.
- Therefore, the longest common prefix is `"fl"`.

## Key Concepts
- String manipulation
- `startswith()` method
- String slicing
- Iteration and while loop
