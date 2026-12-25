class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        # dfs from the top and bottom rows
        # dfs from left and right rows

        # 

        def dfs(r,c, visit, prev):
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (r,c) not in visit and grid[r][c] >= prev:
                visit.add((r,c))

                dfs(r+1, c, visit, grid[r][c])
                dfs(r-1, c, visit, grid[r][c])
                dfs(r, c+1, visit, grid[r][c])
                dfs(r, c-1, visit, grid[r][c])
            else:
                return

        # visited = set()
        pacific, atlantic = set(), set()

        # for r in range(len(grid)):
        #     for c in range(len(grid[0])):

        for r in range(len(grid[0])):
            dfs(0, r, pacific, grid[0][r])
            dfs(len(grid)-1, r, atlantic, grid[len(grid)-1][r])

        for c in range(len(grid)):
            dfs(c,0, pacific, grid[c][0])
            dfs(c,len(grid[0])-1, atlantic, grid[c][len(grid[0])-1])

        res = []

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) in pacific and (r,c) in atlantic:
                    res.append([r,c])

        return res

