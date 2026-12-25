class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)

        for i in range(1, len(nums)):
            prefix[i] = nums[i-1] * prefix[i-1]
            # print(f"prefix[{i}]: {prefix[i]}")
        # print(f"prefix: {prefix}")

        suffix = [1] * len(nums)

        for i in range(len(nums)-2, -1, -1):
            suffix[i] = nums[i+1] * suffix[i+1]

        # print(f"suffix: {suffix}")

        result = []
        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])

        return result