class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # count
        
        # k, v -> num, occur
        values = {}

        for num in nums:
            if num in values:
                return True

            values[num] = 1

        return False
            

