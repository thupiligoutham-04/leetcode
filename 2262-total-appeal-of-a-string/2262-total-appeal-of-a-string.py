class Solution:
    def appealSum(self, s: str) -> int:
        res = 0
        dp = [-1] * 26
        for idx, val in enumerate(s):
            dp[ord(val) - 97] = idx
            res += sum(dp) + 26
        return res