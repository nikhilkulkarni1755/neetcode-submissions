class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        
        l = 0
        vals = set()
        vals.add(s[l])
        maxLen = 1

        for r in range(1,len(s)):
            # this could be while
            while s[r] in vals:
                vals.remove(s[l])
                l+=1

            vals.add(s[r])
            maxLen = max(maxLen, r-l+1)
            

        return maxLen
            