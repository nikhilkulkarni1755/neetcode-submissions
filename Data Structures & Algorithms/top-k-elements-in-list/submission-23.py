class Solution:
    def topKFrequent(self, nums: List[int], num: int) -> List[int]:
        vals = {}

        for n in nums:
            vals[n] = vals.get(n,0) + 1

        heap = []

        for k,v in vals.items():
            heapq.heappush(heap, (-1*v, k))

        result = []

        for i in range(num):
            freq , res = heapq.heappop(heap)
            result.append(res)

        return result

        