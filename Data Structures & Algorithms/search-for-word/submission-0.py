class Solution:
    def exist(self, grid: List[List[str]], word: str) -> bool:
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs(r,c,i):
            if i == len(word):
                return True
            if 0 <= r < rows and 0 <= c < cols and ((r,c) not in visited) and grid[r][c] == word[i]:
                visited.add((r,c))

                res = dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)

                visited.remove((r,c))

                return res

            else:
                return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True

        return False