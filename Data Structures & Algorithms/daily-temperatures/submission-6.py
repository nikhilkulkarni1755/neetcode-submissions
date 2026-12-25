class Solution:
    def dailyTemperatures(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        stack = []
        # print(res)
        for i, a in enumerate(nums):
            while stack and a > stack[-1][1]:
                index, val = stack.pop()
                res[index] = i - index
            stack.append((i, a))
        
        return res