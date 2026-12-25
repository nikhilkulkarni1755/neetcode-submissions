class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = len(nums)
        for i, num in enumerate(nums):
            result = result ^ i ^ num
            # result = result ^ i ^ (num + 1)
            # print(i)
            # print(num)
        return result