# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def traverse(node, low, high):
            if not node:
                return True

            if not (node.val < high and node.val > low):
                return False
            
            return traverse(node.left, low, node.val) and traverse(node.right, node.val, high)

        return traverse(root, float("-infinity"), float("infinity"))