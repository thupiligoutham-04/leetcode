class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def count_waves(num):
            waves = 0

            while num > 99:
                d1 = num % 10
                d2 = (num % 100) // 10
                d3 = (num % 1000) // 100
                if (d1 < d2 > d3) or (d1 > d2 < d3):
                    waves += 1 
                num //= 10
            return waves

        ans = 0
        for num in range(max(num1, 101), num2 + 1):
            ans += count_waves(num)
        return ans