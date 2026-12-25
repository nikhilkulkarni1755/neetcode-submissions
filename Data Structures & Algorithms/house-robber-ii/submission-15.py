class Solution:
    def rob(self, nums: List[int]) -> int:
        def check(nums):
            if len(nums) == 1:
                return nums[0]
            nums[-2] = max(nums[-2], nums[-1])
            for i in range(len(nums)-3, -1, -1):
                nums[i] = max(nums[i+1], nums[i+2] + nums[i])

            return max(nums[0], nums[1])

        # return max(check(nums[:-1]), check(nums[1:]))

        if len(nums) == 1:
            return nums[0]

        t1, t2 = nums[1:], nums[:-1]
        return max(check(t1), check(t2))