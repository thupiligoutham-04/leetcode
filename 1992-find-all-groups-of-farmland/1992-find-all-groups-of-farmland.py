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
                if not land[i][j] or (i and land[i-1][j]) or (j and land[i][j-1]):
                    continue
                fun(i, j)
        return ans