# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if not root:
                return 0
            left, right = 0, 0
            if root.left:
                left = dfs(root.left)
            if root.right:
                right = dfs(root.right)
            
            return 1 + max(left, right)

        return dfs(root)


        