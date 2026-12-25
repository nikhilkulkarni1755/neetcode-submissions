class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # param
            # num arr
        # return
            # bool
        # edge cases
            # if arr len is 0 or null
        # pseudo code
            # we can use a hashmap / dict to store values. 
            # O(N) time
            # O(N) space complexity

            # we could also sort the numbers
            # O(N log N) time
            # O(1) space

        if not nums or len(nums) == 0:
            return False

        values = set()

        for val in nums:
            if val in values:
                return True
            # values.append(val)
            values.add(val)

        return False