class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i, a in enumerate(nums):
            if i > 0 and nums[i-1] == a:
            # if (i + 1) < len(nums) and nums[i+1] == a:
                # print(nums[i-1])
                # print(nums[i])
                continue
            l, r = i + 1, len(nums)-1

            while l < r:
                if a + nums[l] + nums[r] > 0:
                    print("r")
                    r-=1
                elif a + nums[l] + nums[r] < 0:
                    print("l")
                    l+=1
                else:
                    print("e")
                    res.append([a, nums[l], nums[r]])
                    l+=1
                    r-=1
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
            # while (i + 1) < len(nums) and a == nums[i+1]:
            #     i+=1
        return res