class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k == 0: return 0
        left = ans = 0
        product = 1
        for right in range(len(nums)):
            product *= nums[right]
            if  product >= k:
                while product >= k and left < right:
                    product /= nums[left]
                    left += 1
            if product < k:  
                ans += right - left + 1
        return ans
                
