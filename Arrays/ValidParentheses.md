# Valid Parentheses

## Problem
Given a string `s` containing only the characters `'('`, `')'`, `'{'`, `'}'`, `'['`, and `']'`, determine if the input string is valid.

A string is valid if:
- Every opening bracket has a corresponding closing bracket.
- Brackets are closed in the correct order.
- Every closing bracket matches the most recent unmatched opening bracket.

## Approach: Stack

1. Create an empty stack to store the matching closing brackets.
2. Iterate through each character in the string.
3. If the character is an opening bracket, push its corresponding closing bracket onto the stack.
4. If it is a closing bracket:
   - Check whether the stack is empty. If it is, return `False`.
   - Pop the top element and compare it with the current character.
   - If they do not match, return `False`.
5. After processing all characters, check whether the stack is empty.
6. If the stack is empty, return `True`; otherwise, return `False`.

## Python Solution

```python
class Solution:
    def isValid(self, s):
        stack = []

        for ch in s:
            if ch == '(':
                stack.append(')')
            elif ch == '[':
                stack.append(']')
            elif ch == '{':
                stack.append('}')
            else:
                if not stack:
                    return False

                if stack.pop() != ch:
                    return False

        return len(stack) == 0
```

## Example

**Input:**
```python
s = "()[]{}"
```

**Output:**
```python
True
```

**Explanation:**

- `'('` expects `')'`, so `')'` is pushed onto the stack.
- `'['` expects `']'`, so `']'` is pushed.
- `']'` matches the top element and is removed.
- `'{'` expects `'}'`, so `'}'` is pushed.
- `'}'` matches and is removed.
- All brackets are correctly matched, so the output is `True`.

## Complexity Analysis

- **Time Complexity:** O(n) – Each character is processed only once.
- **Space Complexity:** O(n) – In the worst case, all characters may be opening brackets and stored in the stack.

## Key Concepts
- Stack Data Structure
- LIFO (Last In, First Out)
- String Traversal
- Conditional Statements
- Stack Push and Pop Operations
