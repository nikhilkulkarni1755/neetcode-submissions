class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set()

        for n in nums:
            vals.add(n)

        res = 0
        check = []

        for n in nums:
            if n - 1 not in vals:
                check.append(n)
        
        for n in check:
            index = n
            total = 1
            while index in vals:
                res = max(res, total)
                total += 1
                index += 1

        return res