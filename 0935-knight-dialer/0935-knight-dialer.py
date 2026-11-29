class Solution:
    def knightDialer(self, n: int) -> int:
        moves = [[4,6], [6, 8], [7, 9], [4, 8], [3,9,0], [], [1,7,0],[2,6], [1,3], [2, 4]]
        MOD = 10 ** 9 + 7
        dp = [1] * 10
        for _ in range(n - 1):
            new_dp = [1] * 10
            for i in range(10):
                summ = 0
                for m in moves[i]:
                    summ = summ + dp[m] % MOD
                new_dp[i] = summ
            dp = new_dp
        return sum(dp) % MOD