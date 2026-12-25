class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        vals = {}
        result = 0
        l = 0

        for r in range(len(s)):
            vals[s[r]] = 1 + vals.get(s[r], 0)

            while (r - l + 1) - max(vals.values()) > k:
                vals[s[l]] -= 1
                l+=1
            # r += 1

            result = max(result, r - l + 1)

        return result