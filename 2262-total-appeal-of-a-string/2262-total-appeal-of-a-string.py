class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        res = 0
        dp = [-1] * 26
        for idx, val in enumerate(s):
            # dp[idx] = dp[idx - 1].copy()
            # dp[idx][s[idx]] = idx
            dp[ord(val) - 97] = idx
            res += sum(dp) + 26

        # for i in range(n):
        #     sub_total = 0
        #     for ch in dp[i]:
        #         sub_total += dp[i].get(ch, 0) + 1
        #     res += sub_total
        return res