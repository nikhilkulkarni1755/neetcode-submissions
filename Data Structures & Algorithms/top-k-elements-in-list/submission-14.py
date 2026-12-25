class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if nums == [] or not nums: return []

        nums.sort()

        vals = [[] for _ in range(len(nums))]

        i = 0

        while i < len(nums):
            j = i

            count = 1

            while j < len(nums)-1 and nums[j+1] == nums[j]:
                j+=1 
                count += 1

            vals[count-1].append(nums[i])

            i = j + 1

        # return top k

        result = []

        for i in range(len(nums)-1, -1, -1):
            if vals[i]:
                for n in vals[i]:
                    if len(result) < k:
                        result.append(n)

        return result
