class Solution:

    def calculate(self, nums):
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        cache = [-1] * len(nums)

        def dfs(i):
            if i >= len(nums):
                return 0
            if cache[i] != -1:
                return cache[i]
            cache[i] = max(dfs(i+1), nums[i] + dfs(i+2))
            return cache[i]

        return max(dfs(0), dfs(1))

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        arr1, arr2 = nums[:-1], nums[1:]
        return max(self.calculate(arr1), self.calculate(arr2))