class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # find all elements for which there is no n-1
        # this is the start of the sequence. 

        vals = set()

        for n in nums:
            vals.add(n)

        res = 0

        for n in vals:
            if n-1 not in vals:
                # do the calculation here.
                curr = 1
                index = n+1 
                while index in vals:
                    curr += 1
                    index += 1

                res = max(res, curr)
        

        return res