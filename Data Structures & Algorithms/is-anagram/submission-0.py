class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        res = {}
        for i in s:
            # print(i)
            if i in res:
                res[i] = res[i] + 1
            else:
                res[i] = 1

        # same for t
        res2 = {}
        for i in t:
            if i in res2:
                res2[i] = res2[i] + 1
            else:
                res2[i] = 1

        return res == res2