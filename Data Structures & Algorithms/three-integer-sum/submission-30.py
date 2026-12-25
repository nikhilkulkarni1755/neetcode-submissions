class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []

        nums = sorted(nums)

        print(nums)
        for i in range(len(nums)):

            if i > 0 and nums[i-1] == nums[i]:
                continue

            l, r = i + 1, len(nums)-1
            while l < r:
                # if nums[l] == nums[l-1]:
                #     l+=1

                if nums[i] + nums[l] + nums[r] == 0:
                    result.append([nums[i], nums[l], nums[r]])
                    while (l+1) < r and nums[l] == nums[l+1]:
                        l+=1
                    l+=1
                elif nums[i] + nums[l] + nums[r] < 0:
                    while (l+1) < r and nums[l] == nums[l+1]:
                        l+=1
                    l+=1
                else:
                    r-=1

        return result