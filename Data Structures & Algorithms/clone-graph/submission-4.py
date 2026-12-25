"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        def dfs(node):
            if node in nodes:
                return nodes[node]

            copy = Node(node.val)
            nodes[node] = copy

            for n in node.neighbors:
                copy.neighbors.append(dfs(n))
            return copy
        
        # visited = set()
        nodes = {}
        # dfs(node)
        # return nodes[node.val] if node else None

        return dfs(node) if node else None