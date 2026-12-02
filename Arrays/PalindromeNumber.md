# Palindrome Number

- **Platform:** LeetCode
- **Problem Number:** 9
- **Difficulty:** Easy
- **Topic:** Math, String
- **Language:** Python

## Problem Description
Given an integer x, return True if x is a palindrome, and False otherwise.

A palindrome number reads the same backward as forward.

## Approach

1. Convert the integer into a string using `str(x)`.
2. Reverse the string using slicing `[::-1]`.
3. Compare the original string with the reversed string.
4. If both are equal, return True; otherwise, return False.

## Example

Input: x = 121

Output: True

Explanation: 121 reads the same forward and backward.

## Complexity Analysis

- **Time Complexity:** O(d), where d is the number of digits.
- **Space Complexity:** O(d), because we create string representations.

## Python Concept Used
- String conversion
- String slicing (`[::-1]`)
- String comparison

## LeetCode Problem
https://leetcode.com/problems/palindrome-number/
