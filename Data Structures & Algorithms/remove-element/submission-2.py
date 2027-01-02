class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # # length = len(nums)
        # r = len(nums)
        # l = 0
        # # k = 0

        # while l < r:
        #     # if nums[r] == val:
        #     #     r-=1
        #     #     k+=1
        #     if nums[l] == val:
        #         r-=1
        #         nums[l] = nums[r]
        #         # nums[l], nums[r] = nums[r], nums[l]
        #         # k+=1
        #         # r-=1
        #     else:
        #         l+=1
            
        #     # l+=1

        # # return length - k
        # return r

        length = len(nums)
        r = length
        l = 0
        k = 0

        while l < r:
            if nums[r - 1] == val:
                r -= 1
                k += 1
            elif nums[l] == val:
                nums[l], nums[r - 1] = nums[r - 1], nums[l]
                r -= 1
                k += 1
                l += 1
            else:
                l += 1

        return length - k