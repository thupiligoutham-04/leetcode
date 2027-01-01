class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        left = ans = 0
        n = len(nums)
        ans = 0
        for right in range(n):
            if nums[right] == 1:
                ans = max(ans, right - left + 1)
            else:
                left = right + 1
        return ans
