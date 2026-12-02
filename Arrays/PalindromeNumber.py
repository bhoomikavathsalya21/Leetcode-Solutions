class Solution:
    def isPalindrome(self, x):
        original = str(x)
        reversed_string = original[::-1]
        return original == reversed_string
