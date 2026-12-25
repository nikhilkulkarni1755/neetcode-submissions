class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0

        vals = set()
        result = 0

        while r < len(s):
            curr = 0
            while r < len(s) and s[r] not in vals:
                vals.add(s[r])
                r+=1
                result = max(r-l, result)
            else:
                vals.remove(s[l])
                l+=1

        return result
