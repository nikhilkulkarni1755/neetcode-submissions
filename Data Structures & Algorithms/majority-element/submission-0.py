class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # linear time and O(1)

        # linear time and O(n) space can be a dictionary or array where we store how many elements of each. 

        vals = defaultdict(int)

        for n in nums:
            vals[n] += 1

        currmax = -math.inf
        result = 0


        for k, v in vals.items():
            if v >= currmax:
                currmax = v
                result = k

        return result