class Solution:
    def getCount(self, s: str) -> list[int]:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch)-97] += 1
        return tuple(freq)
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for s in strs:
            key = self.getCount(s)
            if key in group:
                group[key].append(s)
            else:
                group[key] = [s]
            
        ans =list(group.values())
        
        return ans