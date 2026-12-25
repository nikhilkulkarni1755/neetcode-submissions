class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(r,c):
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == "1" and (r,c) not in visited:
                visited.add((r,c))
                dfs(r+1, c)
                dfs(r-1, c)
                dfs(r, c-1)
                dfs(r, c+1)

        visited = set()
        if not grid or not grid[0]:
            return 0

        result = 0

        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == "1" and (r,c) not in visited:
                    result += 1
                    dfs(r,c)

        return result
        