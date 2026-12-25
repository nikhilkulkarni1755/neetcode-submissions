class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        # this looks like a bfs problem
        # from one point, fan out and find out

        rows, cols = len(grid), len(grid[0])

        pacific, atlantic = set(), set()

        def dfs(r,c,visit, prevHeight):
            if (0 <= r < rows and 0 <= c < cols and (r,c) not in visit and grid[r][c] >= prevHeight):
                # then we can dfs
                visit.add((r,c))
                dfs(r+1, c, visit, grid[r][c])
                dfs(r-1, c, visit, grid[r][c])
                dfs(r, c+1, visit, grid[r][c])
                dfs(r, c-1, visit, grid[r][c])
            else:
                return

        res = []

        # go over top and bottom (pacific and atlantic)
        for c in range(cols):
            dfs(0, c, pacific, grid[0][c])
            dfs(rows-1, c, atlantic, grid[rows-1][c])

        for c in range(rows):
            dfs(c, 0, pacific, grid[c][0])
            dfs(c, cols-1, atlantic, grid[c][cols-1])

        for r in range(rows):
            for c in range(cols):
                if (r,c) in pacific and (r,c) in atlantic:
                    res.append([r,c])

        return res