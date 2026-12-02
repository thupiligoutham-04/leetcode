class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        zeroes = (set(), set())
        m = len(matrix) ; 
        n = len(matrix[0]); 
        for row in range(m):
            for col in range(n):
                if matrix[row][col] == 0:
                    zeroes[0].add(row)
                    zeroes[1].add(col)
        
        for row in zeroes[0]:
            matrix[row] = [0] * n
        for col in zeroes[1]:
            for row in range(m):
                matrix[row][col] = 0
