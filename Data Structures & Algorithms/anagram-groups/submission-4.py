class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        vals = {}

        for i, s in enumerate(strs):
            val = str(sorted(s))

            if val in vals:
                vals[val].append(i)
            else:
                vals[val]= [i]

        result = []

        for k,v in vals.items():
            temp = []

            for i in v:
                temp.append(strs[i])

            result.append(temp)

        return result


        