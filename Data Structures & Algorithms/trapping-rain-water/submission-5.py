class Solution:
    def trap(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        total = 0
        lMax, rMax = nums[l], nums[r]

        while l < r:
            if nums[l] <= nums[r]:
                lMax = max(lMax, nums[l])
                total += (lMax - nums[l])
                l+=1
            else:
                rMax = max(rMax, nums[r])
                total += (rMax - nums[r])
                r-=1
        return total