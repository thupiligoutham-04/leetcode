class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        n = len(nums)
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            l, r = i + 1, n - 1
            while l < r:
                sum = nums[l] + nums[r]

                if sum == target:
                    lst = [nums[i], nums[l], nums[r]]
                    res.append(lst)
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                elif sum < target:
                    l += 1
                else:
                    r -= 1
            
        return res