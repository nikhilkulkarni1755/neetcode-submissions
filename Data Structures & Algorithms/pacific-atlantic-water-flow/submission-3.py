class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        # visited = set()
        pacific, atlantic = set(), set()

        def dfs(r,c,visit,prevHeight):
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (r,c) not in visit and grid[r][c] >= prevHeight:
                visit.add((r,c))
                dfs(r+1, c, visit, grid[r][c])
                dfs(r-1, c, visit, grid[r][c])
                dfs(r, c+1, visit, grid[r][c])
                dfs(r, c-1, visit, grid[r][c])
            else:
                return

        # go thru first and last row and run dfs on all elements here
        for i in range(len(grid[0])):
            dfs(0, i, pacific, grid[0][i])
            dfs(len(grid)-1, i, atlantic, grid[len(grid)-1][i])

        # go thru first and last col + run dfs on all

        for i in range(len(grid)):
            dfs(i, 0, pacific, grid[i][0])
            dfs(i, len(grid[0])-1, atlantic, grid[i][len(grid[0])-1])

        res = []

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) in pacific and (r,c) in atlantic:
                    res.append([r,c])

        return res