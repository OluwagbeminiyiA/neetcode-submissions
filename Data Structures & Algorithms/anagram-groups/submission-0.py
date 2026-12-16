class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return [strs]

        groups= {}

        ans = []

        for s in strs:
            if "".join(sorted(s)) in groups:
                groups["".join(sorted(s))].append(s)
            else:
                groups["".join(sorted(s))] = [s]

        for value in groups.values():
            ans.append(value)

        
        return ans

        
