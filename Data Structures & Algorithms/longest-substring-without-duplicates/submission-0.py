class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # vals set
        # l, r
        # if curr character in set
        # remove s[l] from vals and l+=1
        # while unique r+=1
        # max substring
        # return

        vals = set()

        l, r = 0, 0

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