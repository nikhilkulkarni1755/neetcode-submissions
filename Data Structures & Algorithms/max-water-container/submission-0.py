class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        maxArea = -1

        while l < r:
            if heights[l] < heights[r]:
                area = (r - l) * heights[l]

                maxArea = max(area, maxArea)

                l += 1

            else:
                area = (r - l) * heights[r]

                maxArea = max(area, maxArea)

                r -= 1

        return maxArea