class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        cache = [[False] * n for _ in range((n))]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i+1 <= 2 or cache[i+1][j-1] == True):
                    cache[i][j] = True

        result = 0

        for i in range(0, n):
            for j in range(0, n):
                if cache[i][j]:
                    result += 1

        return result