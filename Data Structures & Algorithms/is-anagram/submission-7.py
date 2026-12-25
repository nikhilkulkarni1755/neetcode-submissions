class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cache1 = {}
        cache2 = {}

        for c in s:
            if c in cache1:
                cache1[c] += 1
            else: 
                cache1[c] = 1
        for c in t:
            if c in cache2:
                cache2[c] += 1
            else: 
                cache2[c] = 1

        return cache1 == cache2