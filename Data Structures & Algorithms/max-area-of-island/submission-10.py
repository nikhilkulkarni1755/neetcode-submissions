class Solution:
    def maxAreaOfIsland(self, matrix: List[List[int]]) -> int:
        visited = set()
        maxArea = 0
        rows, cols = len(matrix), len(matrix[0])

        def dfs(r,c):
            q = collections.deque()
            q.append((r,c))
            visited.add((r,c))
            area = 1

            while q:
                row,col = q.pop()
                directions=[[0,1],[0,-1],[1,0],[-1,0]]
                for dr,dc in directions:
                    r,c = dr + row, dc + col
                    if r in range(rows) and c in range(cols) and (r,c) not in visited and matrix[r][c] == 1:
                        q.append((r,c))
                        visited.add((r,c))
                        area += 1
            return area
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea, dfs(r,c))

        return maxArea