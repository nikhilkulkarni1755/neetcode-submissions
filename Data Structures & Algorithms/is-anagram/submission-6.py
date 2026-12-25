class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        vals1, vals2 = {}, {}

        for c in s:
            if c in vals1:
                vals1[c] += 1
            else:
                vals1[c] = 1

        for c in t:
            if c in vals2:
                vals2[c] += 1
            else:
                vals2[c] = 1
        
        return vals1 == vals2