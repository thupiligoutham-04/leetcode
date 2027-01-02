class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res = []
        n = len(nums)
        q = deque()

        for i in range(0, n):
            while q and q[0] <= i - k:
                q.popleft()
            while q and nums[q[-1]] <= nums[i]:
                q.pop()
            q.append(i)
            if i >= k-1:
                res.append(nums[q[0]])

        return res
