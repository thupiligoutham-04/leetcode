class Solution:
    def maxArea(self, H: list[int]) -> int:
        l, r = 0, len(H) - 1
        ans = 0
        while l < r:
            if H[l] < H[r]:
                ans = max(ans, (r - l) * H[l])
                l += 1
            else:
                ans = max(ans, (r - l) * H[r])
                r -= 1
        return ans