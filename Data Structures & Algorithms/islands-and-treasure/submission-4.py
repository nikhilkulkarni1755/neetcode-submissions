class Solution:
    def islandsAndTreasure(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])

        q = collections.deque()
        visited = set()

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))

        dist = 0
        # dist = 1

        while q:
            for i in range(len(q)):
                row, col = q.popleft()
                matrix[row][col] = dist

                directions = [[0,1],[0,-1],[1,0],[-1,0]]
                for dr, dc in directions:
                    r,c = dr + row, dc + col
                    if r in range(rows) and c in range(cols) and matrix[r][c] == 2147483647 and (r,c) not in visited:
                        q.append((r,c))
                        visited.add((r,c)) 
            dist += 1