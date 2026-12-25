# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    # O log n
    # worst case: O n

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # base case
        if root == None:
            return None
        if root.left == None and root.right == None:
            return root

        # recursive fxn
        else:
            temp = root.right # 1
            root.right = root.left # 2
            root.left = temp
            self.invertTree(root.left)
            self.invertTree(root.right) 

            return root
            