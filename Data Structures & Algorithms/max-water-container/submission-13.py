class Solution:
    def maxArea(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1

        result = -1

        while l < r:
            area = min(nums[l], nums[r]) * (r-l)

            result = max(result, area)

            if nums[l] <= nums[r]:
                l+=1
            else:
                r-=1

        return result