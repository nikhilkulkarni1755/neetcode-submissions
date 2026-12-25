class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}

        res = []
        for i in range(len(nums)):
            if target - nums[i] in pairs:
                # print(nums[i])
                # print(target - nums[i])
                res.append(pairs[target - nums[i]])
                res.append(i)
            else:
                pairs[nums[i]] = i

        return res