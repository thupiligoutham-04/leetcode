class Solution:
    def nthUglyNumber(self, n: int) -> int:
        if n == 1:
            return 1
        seen = [1]
        i2 = i3 = i5 = 0
        while len(seen) < n:
            n_i2 = seen[i2] * 2
            n_i3 = seen[i3] * 3
            n_i5 = seen[i5] * 5
            next = min(n_i2, n_i3, n_i5)
            if next == n_i2: i2 += 1
            if next == n_i3: i3 += 1
            if next == n_i5: i5 += 1

            seen.append(next)
        
        return seen[-1]