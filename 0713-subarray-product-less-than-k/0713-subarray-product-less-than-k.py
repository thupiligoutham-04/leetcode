class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k < 2: return 0
        left = ans = 0
        product = 1
        for right in range(len(nums)):
            product *= nums[right]
            while product >= k:
                product //= nums[left]
                left += 1
            ans += right - left + 1
        return ans
                
