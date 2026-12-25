class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        l, r = 0, 1
        maxDolla = 0

        # while l <= r and r < len(nums):
        while r < len(nums):
            if nums[l] >= nums[r]:
                l = r
                r+=1
            else:  
                maxDolla = max(maxDolla, nums[r] - nums[l])
                r+=1     

        return maxDolla 