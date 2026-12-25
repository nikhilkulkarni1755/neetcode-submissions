class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        tVals = {}

        for c in t:
            tVals[c] = 1 + tVals.get(c,0)

        l = 0

        have, need = 0, len(tVals)

        res, resLen = [-1, -1], float("infinity")

        vals = {}

        for r in range(len(s)):

            c = s[r]
            vals[c] = 1 + vals.get(c, 0)

            if c in tVals and vals[c] == tVals[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = (r - l + 1)

                vals[s[l]] -= 1
                if s[l] in tVals and vals[s[l]] < tVals[s[l]]:
                    have -= 1
                l += 1

        l, r = res

        return s[l:r+1] if resLen != float("infinity") else ""
