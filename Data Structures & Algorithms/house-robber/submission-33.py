class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]
        
        cache = []

        cache.append(max(0, nums[0]))
        cache.append(max(cache[0], nums[1]))

        for i in range(2, len(nums)):
            cache.append(max(cache[-1], cache[-2] + nums[i]))

        return cache[-1]