class Solution:
    def largestRectangleArea(self, nums: List[int]) -> int:
        maxArea = 0

        stack = []

        for i, a in enumerate(nums):
            start = i
            while stack and stack[-1][1] > a:
                index, val = stack.pop()
                maxArea = max(maxArea, val * (i - index))
                start = index
            stack.append((start, a))

        for i, a in stack:
            maxArea = max(maxArea, a * (len(nums) - i))
        return maxArea