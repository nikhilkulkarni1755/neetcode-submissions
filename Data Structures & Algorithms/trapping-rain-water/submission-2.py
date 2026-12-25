class Solution:
    def trap(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        res = 0

        lMax, rMax = nums[l], nums[r]

        while l < r:
            if nums[l] < nums[r]:
                l+=1
                lMax = max(lMax, nums[l])
                res += (lMax - nums[l])
            elif nums[l] > nums[r]:
                r-=1
                rMax = max(rMax, nums[r])
                res += (rMax - nums[r])
            else:
                l+=1
                lMax = max(lMax, nums[l])
                res += (lMax - nums[l])
        return res


