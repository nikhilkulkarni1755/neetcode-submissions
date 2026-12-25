class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # XOR solution

        # order doesn't matter.

        result = 0

        for n in nums:
            result = result ^ n

        return result

