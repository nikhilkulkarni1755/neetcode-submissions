class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp = [0] * (len(nums))

        if len(nums) < 2:
            return nums[0]

        for i in range(len(nums)-3, -1, -1):
            nums[i] = max(nums[i] + nums[i+2], nums[i+1])
            # print(nums[i])
        # print(f"{nums[0]},{nums[1]}")
        return max(nums[0], nums[1])