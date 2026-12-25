class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        vals = set()

        for n in nums:
            vals.add(n)

        for i in range(0, len(nums)+1):
            if i not in vals:
                return i

        return 0