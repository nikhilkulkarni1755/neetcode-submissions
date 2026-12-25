class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = cur_max = cur_min = nums[0]

        for i in range(1, len(nums)):
            n = nums[i]
            
            # We need to keep the old max to calculate the new min
            old_max = cur_max
            
            # You are now picking the best/worst of 3 options:
            # 1. The number itself (starting over)
            # 2. Number * old_max
            # 3. Number * old_min (this catches the double-negative flip!)
            
            cur_max = max(n, n * old_max, n * cur_min)
            cur_min = min(n, n * old_max, n * cur_min)
            
            res = max(res, cur_max)

        return res