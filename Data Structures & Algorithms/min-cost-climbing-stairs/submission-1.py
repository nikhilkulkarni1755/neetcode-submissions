class Solution:
    def minCostClimbingStairs(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)

        for i in range(2, len(nums) + 1):
            one = dp[i-1] + nums[i-1]
            two = dp[i-2] + nums[i-2]

            dp[i] = min(one, two)
        return dp[len(nums)]