class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = nums[0]
        currSum = 0

        for n in nums:
            if currSum < 0:
                currSum = 0
            currSum += n
            result = max(currSum, result)
            
        return result