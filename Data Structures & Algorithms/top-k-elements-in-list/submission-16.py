class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        if not nums or nums == []: return []
        
        vals = [[] for _ in range(len(nums))]

        nums.sort()

        i = 0

        while i < len(nums):
            j = i + 1
            count = 1
            while j < len(nums) and nums[j] == nums[i]:
                count += 1
                j+=1
            vals[count-1].append(nums[i])
            i = j

        result = []

        for i in range(len(vals)-1, -1, -1):
            if vals[i]:
                for n in vals[i]:
                    if len(result) < k:
                        result.append(n)

        return result
