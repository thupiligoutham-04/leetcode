class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max2 = nlargest(2, nums)
        min2 = nsmallest(2, nums)
        maximum = max(abs(max2[0] * max2[1]), abs(min2[0] * min2[1]), abs(max2[0] * min2[0]))
        return 10 ** 5 * maximum