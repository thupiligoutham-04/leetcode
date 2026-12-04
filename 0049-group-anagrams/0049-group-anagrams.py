class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for s in strs:
            key = "".join(sorted(s))
            if key in group:
                group[key].append(s)
            else:
                group[key] = [s]
            
        ans = []
        for l in group.values():
            ans.append(l)
        
        return ans