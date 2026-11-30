class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid); print(n)
        dp = [[0] * n for _ in range(n)]
        dp[0] = grid[0]
        for i in range(1, n):
            for j in range(n):
                minimum = min(dp[i-1][:j] + dp[i-1][j + 1:])
                dp[i][j] = minimum + grid[i][j]
        
        return min(dp[n-1])