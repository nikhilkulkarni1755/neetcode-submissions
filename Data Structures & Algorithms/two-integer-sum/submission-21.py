class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        vals = {}

        for i in range(len(nums)):
            if target - nums[i] in vals:
                return [min(i, vals[target-nums[i]]), max(i, vals[target-nums[i]])]
            vals[nums[i]] = i

        # return 