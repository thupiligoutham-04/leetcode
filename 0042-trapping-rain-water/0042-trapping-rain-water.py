class Solution:
    def trap(self, H: list[int]) -> int:
        ans = 0
        lmax, rmax = H[0], H[-1]
        i, j = 0, len(H) - 1
        while i < j:
            if lmax < rmax:
                i += 1
                if lmax < H[i]:
                    lmax = H[i]
                else:
                    ans += lmax - H[i]
            else:
                j -= 1
                if rmax < H[j]:
                    rmax = H[j]
                else:
                    ans += rmax - H[j]
        return ans