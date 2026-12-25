class Solution:
    def islandsAndTreasure(self, matrix: List[List[int]]) -> None:
        visited = set()
        rows, cols = len(matrix), len(matrix[0])
        q = collections.deque()
        

        def multiBFS():
            dist = 0
            while q:
                for i in range(len(q)):
                    r,c = q.popleft()
                    matrix[r][c] = dist
                
                    directions = [[0,1],[0,-1],[1,0],[-1,0]]
                    for dr,dc in directions:
                        row, col = r + dr, c + dc    
                        if not (row < 0 or row == rows or col < 0 or col == cols or (row,col) in visited or matrix[row][col] == -1):
                            q.append((row,col))
                            visited.add((row,col))

                dist += 1
        
                


        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        multiBFS()