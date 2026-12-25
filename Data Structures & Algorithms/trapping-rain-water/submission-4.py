class Solution:
    def trap(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        total = 0

        maxL, maxR = nums[l], nums[r]

        while l < r:
            if nums[l] <= nums[r]:
                maxL = max(maxL, nums[l])
                total += (maxL - nums[l])
                l+=1
            else:
                maxR = max(maxR, nums[r])
                total += (maxR - nums[r])
                r-=1
        return total