class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []

        nums.sort()

        vals = [[] for _ in range(len(nums))]
        result = []

        i = 0

        while i < len(nums):
            j = i
            count = 1
            while j + 1 < len(nums) and nums[j+1] == nums[j]:
                count+=1
                j+=1
                
            vals[count-1].append(nums[i])
            i = j+1

        for i in range(len(vals)-1, -1, -1):
            if vals[i]:
                for v in vals[i]:
                    if len(result) < k:
                        result.append(v)

        return result

            