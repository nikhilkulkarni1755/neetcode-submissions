class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [1 for _ in range(len(nums))], [1 for _ in range(len(nums))]
        print(prefix)
        print('what')
        print(suffix)

        for i in range(1, len(nums)):
            prefix[i] = nums[i-1] * prefix[i-1]
        for i in range(len(nums)-2, -1, -1):
            suffix[i] = nums[i+1] * suffix[i+1]

        result = []

        print(prefix)
        print('what')
        print(suffix)

        for i in range(len(prefix)):
            result.append(prefix[i] * suffix[i])

        return result
