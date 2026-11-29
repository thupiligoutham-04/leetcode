class Solution:
    def countVowelStrings(self, n: int) -> int:
        dp = [1] * 5
        for _ in range(n):
            new_dp = [1] * 5
            for i in range(3, -1, -1):
                new_dp[i] = new_dp[i + 1] + dp[i]
            dp = new_dp
        return dp [0]