class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l, r = 0, len(s)-1

        if len(s) != len(t):
            return False

        s_vals = {}
        t_vals = {}

        for c in s:
            if c in s_vals:
                s_vals[c] += 1
            else:
                s_vals[c] = 1

        for c in t:
            if c in t_vals:
                t_vals[c] += 1
            else:
                t_vals[c] = 1

        return s_vals == t_vals