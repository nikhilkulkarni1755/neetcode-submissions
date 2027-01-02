class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []

        vals = defaultdict(list)

        for i in range(len(strs)):
            s = strs[i]
            s = sorted(s)
            vals[str(s)].append(i)

        for k, v in vals.items():
            res = []
            for s in v:
                # print(strs[s])
                res.append(strs[s])
                # res.append(strs[res])
            result.append(res)
        return result
