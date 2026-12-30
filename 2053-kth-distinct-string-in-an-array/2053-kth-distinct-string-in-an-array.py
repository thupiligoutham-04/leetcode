class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = Counter(arr)
        for s in d:
            print(s)
            if d[s] == 1:
                k -= 1
                if 0 == k:
                    return s
        return ""