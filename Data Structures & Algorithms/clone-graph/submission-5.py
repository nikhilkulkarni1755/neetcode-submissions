"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = set()
        vals = {}

        def dfs(node):
            if not node:
                return None
            if node.val in vals:
                return vals[node.val]

            copy = Node(node.val)
            vals[node.val] = copy

            for n in node.neighbors:
                copy.neighbors.append(dfs(n))

            return copy

        
        return dfs(node)
