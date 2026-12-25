class Solution:
    def numIslands(self, matrix: List[List[str]]) -> int:
        islands = 0
        visited = set()

        rows, cols = len(matrix), len(matrix[0])

        def bfs(r,c):
            q = collections.deque()

            q.append((r,c))

            visited.add((r,c))

            while q:
                # for i in range(len(q)):
                row, col = q.popleft()

                # if (row,col) in visited or matrix[row][col] == "0":
                #     return

                directions = [[0,1],[0,-1],[1,0],[-1,0]]

                for dr, dc in directions:
                    r, c = dr + row, dc + col
                    if r in range(rows) and c in range(cols) and (r,c) not in visited and matrix[r][c] == "1":
                        q.append((r,c))
                        visited.add((r, c))

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    islands += 1

        return islands