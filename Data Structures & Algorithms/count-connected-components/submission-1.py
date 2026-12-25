class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        rank = [1] * n

        def find(n):
            res = n
            while res != parent[res]:
                parent[res] = parent[parent[res]]
                res = parent[res]

            return res

        def union(x,y):
            x,y = find(x), find(y)
            if x == y:
                return 0

            if rank[y] > rank[x]:
                parent[x] = y
                rank[y] += rank[x]
            else:
                parent[y] = x
                rank[x] += rank[y]

            return 1

        res = n

        for x,y in edges:
            res -= union(x,y)

        return res

            
        