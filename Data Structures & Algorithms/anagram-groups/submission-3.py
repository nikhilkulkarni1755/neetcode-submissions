class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        vals = {}
        result = []

        for i in range(len(strs)):
            s = str(sorted(strs[i]))
            if s in vals:
                vals[s].append(i)
            else:
                vals[s] = [i]

        for k, v in vals.items():
            res = []
            for index in v:
                res.append(strs[index])
            result.append(res)

        return result

        