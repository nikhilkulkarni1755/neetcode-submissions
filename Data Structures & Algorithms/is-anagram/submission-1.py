class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        svals, tvals = {}, {}

        for i in s:
            if i in svals:
                svals[i] += 1
            else:
                svals[i] = 1
        
        for i in t:
            if i in tvals:
                tvals[i] += 1
            else:
                tvals[i] = 1
        return svals == tvals
        