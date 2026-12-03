# Roman to Integer

## Description
This solution converts a Roman numeral into an integer using Python.

## Approach
- Use a dictionary to store Roman numeral values.
- Traverse the given string character by character.
- Subtract the current value if it is smaller than the next value.
- Otherwise, add the current value to the total.
- Return the final integer.

## Example
**Input:** `"MCMXCIV"`

**Output:** `1994`

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(1)
