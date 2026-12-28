class Solution:
    def rob(self, nums: List[int]) -> int:

        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]


        print(nums[1:])
        print(nums[:-1])
        return max(self.traverse(nums[1:]), self.traverse(nums[:-1]))
    def traverse(self, nums: List[int]) -> int:
        cache = []

        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]

        cache.append(max(0, nums[0]))
        cache.append(max(cache[0], nums[1]))

        for i in range(2, len(nums)):
            cache.append(max(cache[i-2] + nums[i], cache[i-1]))

        return cache[-1]

