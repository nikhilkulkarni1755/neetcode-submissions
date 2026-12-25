class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        vals = {}
        
        for i, s in enumerate(strs):
            edit = str(sorted(s))
            
            if edit in vals:
                vals[edit].append(i)
            else:
                vals[edit] = [i]

        result = []
        
        for k,v in vals.items():
            curr = []
            for items in v:
                curr.append(strs[items])

            result.append(curr)

        return result