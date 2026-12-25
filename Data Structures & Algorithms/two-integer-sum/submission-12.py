class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # O(n) - we can do it using a hashmap, space O(n)
        # if it were sorted, O(n log n) but then 2 ptrs (O(n)). 

        vals = {}

        for i, num in enumerate(nums):
            if target - num in vals:
                return [min(vals[target - num], i), max(vals[target - num], i)]
            else:
                vals[num] = i