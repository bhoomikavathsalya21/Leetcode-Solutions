# Reverse Integer

- **Platform:** LeetCode
- **Problem Number:** 7
- **Difficulty:** Medium
- **Topic:** Math
- **Language:** Python

## Problem Description
Given a signed 32-bit integer, reverse its digits. If the reversed integer goes outside the signed 32-bit integer range, return 0.

## Approach

1. Check whether the number is negative or positive.
2. Store its sign separately.
3. Convert the number into its absolute value.
4. Extract the last digit using the modulo operator (`% 10`).
5. Build the reversed number using `result * 10 + digit`.
6. Remove the last digit using integer division (`// 10`).
7. Restore the original sign.
8. Check the 32-bit signed integer range.

## Complexity Analysis

- **Time Complexity:** O(log n) – We process each digit once.
- **Space Complexity:** O(1) – We use only a constant amount of extra space.

## Important Concepts
- Modulo operator (%)
- Integer division (//)
- While loop
- Conditional statements
- Integer overflow

## LeetCode Problem
https://leetcode.com/problems/reverse-integer/
