class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = [[] for _ in range(len(nums)+1)]

        nums.sort()

        l, r = 0, 0

        while r < len(nums):
            count = 1
            while r < len(nums) and nums[l] == nums[r]:
                count+=1
                r+=1

            vals[count-1].append(nums[l])
            l = r

        result = []

        for i in range(len(vals)-1, -1, -1):
            
            if vals[i]:

                for c in vals[i]:
                    if len(result) < k:
                        result.append(c)

        return result 