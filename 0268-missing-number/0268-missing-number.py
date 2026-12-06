class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            while nums[i] != i and nums[i] < n:
                idx = nums[i]
                nums[i], nums[idx] = nums[idx], nums[i]
        
        for i in range(n):
            if nums[i] != i:
                return i
        return n
            