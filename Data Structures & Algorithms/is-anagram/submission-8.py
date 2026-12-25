class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cs, ct = {}, {}

        for c in s:
            if c in cs:
                cs[c] += 1
            else:
                cs[c] = 1

        for c in t:
            if c in ct:
                ct[c] += 1
            else:
                ct[c] = 1

        return cs == ct