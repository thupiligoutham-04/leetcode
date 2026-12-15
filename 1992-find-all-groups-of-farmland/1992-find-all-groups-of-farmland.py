class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def fun(i, j):
            x,y = i, j
            while y+1 < n and land[x][y+1]:
                y += 1
            while x+1 < m and land[x+1][y]:
                x += 1
            ans.append([i, j, x, y])
        m, n = len(land), len(land[0])
        ans = []
        for i in range(m):
            for j in range(n):
                if land[i][j]:
                    if i == 0 and j == 0:
                        fun(i, j)
                    elif i == 0 and land[i][j-1] == 0:
                        fun(i, j)
                    elif j == 0 and land[i-1][j] == 0:
                        fun(i, j)
                    elif land[i-1][j] == 0 and land[i][j-1] == 0:
                        fun(i, j)
        return ans