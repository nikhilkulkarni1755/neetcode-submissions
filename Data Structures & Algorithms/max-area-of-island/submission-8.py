class Solution:
    def maxAreaOfIsland(self, matrix: List[List[int]]) -> int:
        maxArea = 0
        visited = set()
        rows, cols = len(matrix), len(matrix[0])

        def bfs(r,c):
            q = collections.deque()
            q.append((r,c))
            visited.add((r,c))
            area = 0

            while q:
                row, col = q.popleft()
                area += 1
                directions = [[0,1],[0,-1],[1,0],[-1,0]]
                for dr,dc in directions:
                    r,c = dr + row, dc + col
                    if r in range(rows) and c in range(cols) and (r,c) not in visited and matrix[r][c] == 1:
                        q.append((r,c))
                        visited.add((r,c))
                        # area += 1
            return area
        
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea, bfs(r,c))

        return maxArea