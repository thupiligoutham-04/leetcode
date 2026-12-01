class Solution:
    def isPalindrome(self, s: str) -> bool:
        x = ''.join(filter(lambda x: x.isalnum(), s)).lower()
        return x == x[::-1]