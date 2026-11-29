class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        @cache
        def getPower(x : int) -> int:
            if x == 1:
                return 0
            if x % 2:
                return 1 + getPower(x * 3 + 1)
            else:
                return 1 + getPower(x / 2)
        
        nums = list(range(lo, hi + 1))
        nums.sort(key = getPower)
        return nums[k-1]
        