class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = float('-inf')
        max2 = float('-inf')
        min1 = float('inf')
        min2 = float('inf')

        for num in nums:
            if num > max1:
                max2 = max1
                max1 = num
            elif num > max2:
                max2 = num
            
            if num < min1:
                min2 = min1
                min1 = num
            elif num < min2:
                min2 = num

        maximum = max(abs(max1 * max2), abs(min2 * min1), abs(max1 * min1))
        print(max1, max2, min1, min2, maximum)
        return 10 ** 5 * maximum