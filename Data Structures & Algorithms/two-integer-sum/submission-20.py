class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        cache = {}

        for i in range(0, len(nums)):
            if target - nums[i] in cache:
                return [min(cache[target-nums[i]], i), max(cache[target-nums[i]], i)]

            cache[nums[i]] = i

        return []