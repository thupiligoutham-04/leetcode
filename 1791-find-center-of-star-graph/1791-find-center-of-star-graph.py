class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] in (edges[1][0], edges[1][1]):
            return edges[0][0]
        return edges[0][1]