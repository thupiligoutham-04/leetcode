class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        left = ans = 0
        n = len(nums)
        for  right, num in enumerate(nums):
            if num == 1:
                ans = max(ans, right - left + 1)
            else:
                left = right + 1
        return ans
