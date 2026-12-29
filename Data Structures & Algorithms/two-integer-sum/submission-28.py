class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # vals = set()
        vals = {}

        for n in range(len(nums)):
            if target - nums[n] in vals:
                return [vals[target - nums[n]], n] 
            vals[nums[n]] = n