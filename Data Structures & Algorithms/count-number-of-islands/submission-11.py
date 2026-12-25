class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(r,c):
            if (r,c) not in visited and 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == "1":
                visited.add((r,c))
                dfs(r+1, c)
                dfs(r-1, c)
                dfs(r, c+1)
                dfs(r, c-1)
            else:
                return

        if not grid or not grid[0]:
            return 0

        res = 0

        visited = set()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == "1":
                    res += 1
                    dfs(r,c)

        return res