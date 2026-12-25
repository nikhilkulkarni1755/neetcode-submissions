class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, stack, total):
            if total == target:
                res.append(stack.copy())
                return
            if total > target or i >= len(nums):
                return
            stack.append(nums[i])
            dfs(i, stack, nums[i] + total)
            stack.pop()
            dfs(i+1, stack, total)

        dfs(0, [], 0)
        return res