class Solution:
    def minimumBuckets(self, H: str) -> int:
        if ((n:=len(H)) == 1 and H[0] == 'H') or 'HHH' in H or H[:2] == 'HH' or H[-2:] == 'HH':
            return -1

        dp = [0] * n

        if H[0] == 'H':
            dp[1] = 1 

        for i in range(1, n-1):
            if H[i] == 'H':
                if i > 0 and dp[i-1] == 0:
                    dp[i+1] = 1
        
        if H[-1] == 'H':
            dp[-2] = 1
        print(dp)
        # for i inrange(n-1,0,-1):
        #     if H[i] == 'H':
        #         dp[i-1] = 1 
        return sum(dp)
        