class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        rez = []

        subsetz = []

        def dfs(i):
            if i >= len(nums):
                rez.append(subsetz.copy())
                return
            subsetz.append(nums[i])
            dfs(i+1)
            subsetz.pop()
            dfs(i+1)
        dfs(0)

        return rez    