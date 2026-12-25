class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums:
            return []
        l, r = 0, len(nums) - 1

        while l < r:
            s = nums[l] + nums[r]
            if s > target:
                r-=1
            elif s < target:
                l+=1
            else:
                return [l + 1, r + 1]