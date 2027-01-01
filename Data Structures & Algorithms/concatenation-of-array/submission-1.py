class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # res = []

        # for n in nums:
        #     res.append(n)
        # for n in nums:
        #     res.append(n)

        # return res

        res = [0 for _ in range(len(nums) * 2)]

        # print(res)

        for i in range(len(nums)):
            res[i], res[i + len(nums)] = nums[i], nums[i]

        return res