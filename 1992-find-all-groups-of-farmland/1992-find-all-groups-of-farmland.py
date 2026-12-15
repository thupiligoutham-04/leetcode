class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0 and land[i][j]:
                    # topLeft = i, j
                    x,y = i, j
                    while y < n and land[x][y]:
                        y += 1
                    y -= 1
                    while x < m and land[x][y]:
                        x += 1
                    x -= 1
                    # bottomRight = x, y
                    ans.append([i, j, x, y])
                elif i == 0 and land[i][j] and land[i][j-1] == 0:
                    # topLeft = i, j
                    x,y = i, j
                    while y < n and land[x][y]:
                        y += 1
                    y -= 1
                    while x < m and land[x][y]:
                        x += 1
                    x -= 1
                    # bottomRight = x, y
                    ans.append([i, j, x, y])
                elif j == 0 and land[i][j] and land[i-1][j] == 0:
                    # topLeft = i, j
                    x,y = i, j
                    while y < n and land[x][y]:
                        y += 1
                    y -= 1
                    while x < m and land[x][y]:
                        x += 1
                    x -= 1
                    # bottomRight = x, y
                    ans.append([i, j, x, y])
                elif land[i-1][j] == 0 and land[i][j] and land[i][j-1] == 0:
                    # topLeft = i, j
                    x,y = i, j
                    while y < n and land[x][y]:
                        y += 1
                    y -= 1
                    while x < m and land[x][y]:
                        x += 1
                    x -= 1
                    # bottomRight = x, y
                    ans.append([i, j, x, y])
        return ans