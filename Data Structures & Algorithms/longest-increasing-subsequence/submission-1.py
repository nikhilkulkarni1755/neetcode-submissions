class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        grid = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(n, -1, -1):
                prev_idx = j - 1  # j=0 → no previous element
                
                if j == 0 or nums[prev_idx] < nums[i]:  # can include nums[i]
                    include = 1 + grid[i + 1][i + 1]    # take it; new prev = i
                    exclude = grid[i + 1][j]             # skip it; prev unchanged
                    grid[i][j] = max(include, exclude)
                else:                                     # must skip
                    grid[i][j] = grid[i + 1][j]

        return grid[0][0]