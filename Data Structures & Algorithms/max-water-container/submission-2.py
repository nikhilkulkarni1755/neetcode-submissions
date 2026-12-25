class Solution:
    def maxArea(self, nums: List[int]) -> int:
        maxArea = 0

        l, r = 0, len(nums) - 1

        while l < r:
            maxArea = max(maxArea, ((r - l) * min(nums[l], nums[r])))

            if nums[l] > nums[r]:
                r-=1
            else:
                l+=1
        return maxArea

