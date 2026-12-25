class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        nums.sort()

        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            l, r = i+1, len(nums)-1

            while l < r:
                val = nums[i] + nums[l] + nums[r]
                if val > 0:
                    r-=1
                elif val < 0:
                    l+=1
                else:
                    result.append([nums[i], nums[l], nums[r]])
                    l+=1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
                    r-=1

        return result