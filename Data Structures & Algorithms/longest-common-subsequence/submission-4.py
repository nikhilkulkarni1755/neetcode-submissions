class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        r = len(text1)
        c = len(text2)

        cache = [[0] * (c+1) for _ in range(r+1)]

        # i, j = r + 1, c + 1

        # print(cache)

        # i don't need to prefill cache

        # while i >= 0:
        #     j = c-1
        #     while j >= 0:
        #         if text1[i] == text2[j]:
        #             cache[i][j] = 1 + cache[i+1][j+1]
        #             i-=1
        #             j-=1
        #         else:
        #             cache[i][j] = max(cache[i-1][j], cache[i][j-1])
        #             j-=1

        for x in range(r - 1, -1, -1):
            for y in range(c - 1, -1, -1):
                if text1[x] == text2[y]:
                    cache[x][y] = 1 + cache[x+1][y+1]
                else:
                    cache[x][y] = max(cache[x+1][y], cache[x][y+1])

        return cache[0][0]

        