class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def bfs(r,c):
            # print('inside bfs')
            area = 0
            q = collections.deque()
            q.append((r,c))
            visit.add((r,c))
            while q:
                row, col = q.popleft()
                area += 1
                directions = [[1,0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    r,c = row + dr, col + dc
                    if (r in range(rows) and c in range(cols) and grid[r][c] == 1 and (r,c) not in visit):
                        q.append((r,c))
                        visit.add((r,c))
            # print(area)
            return area
        
        if not grid:
            return 0
        # print('anything please print')
        # if not grid[0]:
        #     return 0
        rows, cols = len(grid), len(grid[0])
        visit = set()
        maxArea = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visit:
                    # print('found a 1')
                    maxArea = max(maxArea, bfs(r,c))
                    

        return maxArea
        
        