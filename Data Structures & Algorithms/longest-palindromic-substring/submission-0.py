class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        resIndex, resLen = 0, 0

        # 2d graph

        cache = [[False] * n for _ in range(n)]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i+1 <= 2 or cache[i+1][j-1]):
                    cache[i][j] = True
                    if resLen < j - i + 1:
                        resIndex = i
                        resLen = j - i + 1

        return s[resIndex: resIndex + resLen]