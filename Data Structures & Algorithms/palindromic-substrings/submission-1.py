class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        # resIndex, resLen = 0, 0

        # 2d graph

        cache = [[False] * n for _ in range(n)]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i+1 <= 2 or cache[i+1][j-1]):
                    cache[i][j] = True
                    # if resLen < j - i + 1:
                    #     resIndex = i
                    #     resLen = j - i + 1

        res = 0
        for i in range(0, n):
            for j in range(0, n):
                if cache[i][j]:
                    res += 1
        return res