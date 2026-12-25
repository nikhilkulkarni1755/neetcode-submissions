class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set()

        for n in nums:
            vals.add(n)

        result = 0

        for n in nums:
            if n-1 not in vals:
                # this is the start of the sequence.
                count = 1
                index = 1
                curr = n
                while curr + 1 in vals:
                    count += 1
                    curr += 1

                result = max(result, count)

        return result