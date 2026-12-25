class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set()

        for n in nums:
            vals.add(n)

        # go thru all items and find the one without and 

        res = 0

        for val in vals:
            if val - 1 not in vals:
                curr = 1
                while val + 1 in vals:
                    curr += 1
                    val += 1

                res = max(curr, res)

        return res