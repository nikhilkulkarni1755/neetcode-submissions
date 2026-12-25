class Solution:
    def trap(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        maxL, maxR = nums[l], nums[r]
        area = 0
        while l < r:
            if nums[l] <= nums[r]:
                maxL = max(nums[l], maxL)
                area += (maxL - nums[l])
                l+=1
            else:
                maxR = max(nums[r], maxR)
                area += (maxR - nums[r])
                r-=1
        return area
