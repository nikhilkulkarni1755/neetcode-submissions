class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        vals = {}
        
        for i, v in enumerate(nums):
            if target - v in vals:
                return [min(vals[target-v], i), max(vals[target-v], i)]

            vals[v] = i

        
