class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # add to hashmap
        # 1, a, 2, c etc
        # compare both hashmaps
        # O(n) time complexity and O(n) space complexity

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
        # for i, c in enumerate(t):
        #     vals2[i] = c
        return vals1 == vals2