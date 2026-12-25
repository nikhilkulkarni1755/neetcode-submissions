class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(x,y):
            if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and (x,y) not in visited and grid[x][y] == "1":
                visited.add((x,y))
                dfs(x+1,y)
                dfs(x-1,y)
                dfs(x,y+1)
                dfs(x,y-1)
                # dfs(x+1, y+1)
                # dfs(x-1, y-1)

        def bfs():
            q = collections.deque()
            q.append((0,0))

            while q:
                for r in range(len(q)):
                    x,y = q.popleft()
                    
                    if grid[x][y] == "1":
                        res += 1
                        # mark all 1s as visited via dfs
                        dfs(x,y)

                    directions = [[0,1],[0,-1],[1,0],[-1,0]]

                    for dx, dy in directions:
                        if 0 <= dx+x < len(grid) and 0 <= dy+y < len(grid[0]) and (dx+x, dy+y) not in visited:
                            q.append((dx+x,dy+y))
 
        visited = set()
        
        if not grid or not grid[0]:
            return 0
        
        res = 0
        # bfs()

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == "1" and (x,y) not in visited:
                    res+=1
                    dfs(x,y)
        return res
