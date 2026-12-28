class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [1, 1]

        # 0 and 1

        for i in range(2, n + 1):
            cache.append(cache[i-1] + cache[i-2])

        return cache[-1]