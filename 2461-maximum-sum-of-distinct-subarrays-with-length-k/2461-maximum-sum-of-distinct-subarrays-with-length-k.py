class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        windowSum = nums[:k]
        d = {}
        sum_ = 0
        for num in nums[:k]:
            d[num] = d.get(num, 0) + 1
            sum_ += num
        left = 0
        ans = 0 if len(d) < k else sum_

        for right in range(k, len(nums)):
            if d[nums[left]] > 1:
                d[nums[left]] -= 1
            else:
                del d[nums[left]]

            d[nums[right]] = d.get(nums[right], 0) + 1
            sum_ += nums[right]
            sum_ -= nums[left]
            left += 1
            if len(d) == k:
                ans = max(ans, sum_)

        return ans