class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for s in strs:
            key = tuple(sorted(s))
            if key in group:
                group[key].append(s)
            else:
                group[key] = [s]
            
        ans =list(group.values())
        
        return ans