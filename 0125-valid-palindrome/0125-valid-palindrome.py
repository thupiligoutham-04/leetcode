class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = []
        print(s)
        for ch in s:
            if ch.isalnum(): l.append(ch.lower())
        rev = "".join(l)
        return rev == rev[::-1]
        