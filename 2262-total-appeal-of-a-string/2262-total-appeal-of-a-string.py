class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        dp = [{}] * n
        dp[0][s[0]] = 0
        for idx in range(1, n):
            dp[idx] = dp[idx - 1].copy()
            dp[idx][s[idx]] = idx

        res = 0
        arr = [0] * n
        for i in range(n):
            sub_total = 0
            for ch in dp[i]:
                sub_total += dp[i].get(ch, 0) + 1
            arr[i] = sub_total
            res += sub_total
        # print(arr)
        return res