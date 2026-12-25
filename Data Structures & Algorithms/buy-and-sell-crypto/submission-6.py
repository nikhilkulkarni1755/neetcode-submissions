class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        l,r = 0, 1
        maxProfit = 0
        while r < len(nums):
            if nums[l] <= nums[r]:
                maxProfit = max(nums[r] - nums[l], maxProfit)
            else:
                l = r
            r += 1
        return maxProfit
