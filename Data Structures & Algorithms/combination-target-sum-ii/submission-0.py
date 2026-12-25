class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def dfs(i, stack, total):
            if total == target:
                res.append(stack.copy())
                return
            if total >= target or i >= len(nums):
                return
            stack.append(nums[i])
            dfs(i+1, stack, nums[i] + total)
            stack.pop()
            while i + 1 < len(nums) and nums[i+1] == nums[i]:
                i+=1
            
            dfs(i+1, stack, total)
        dfs(0, [], 0)
        return res
