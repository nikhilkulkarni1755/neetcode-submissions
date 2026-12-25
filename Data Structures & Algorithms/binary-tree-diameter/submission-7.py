# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        def dfs(root):
            if root is None:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)

            self.res = max(self.res, left + right)
            return 1 + max(left, right)

        self.res = 0
        dfs(root)
        return self.res
        
        # if root is None:
        #     return -1
        # if root.left is None and root.right is None:
        #     return 1
        # return 2 + max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))
        