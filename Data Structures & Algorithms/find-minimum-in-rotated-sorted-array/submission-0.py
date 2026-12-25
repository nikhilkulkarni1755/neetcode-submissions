class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        if nums[l] < nums[r]:
            return nums[l]

        # so it is a rotated array



        while l < r:
            mid = (l + r) // 2
            
            if nums[mid] <= nums[r]:
                # move r to the left
                r = mid
            else:
                # move l to the right
                l = mid + 1

        return nums[l]
        