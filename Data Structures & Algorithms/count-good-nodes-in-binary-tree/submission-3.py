# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def count(root, maxValue):
            if root is None:
                return 0

            res = 1 if root.val >= maxValue else 0
            maxVal = max(root.val, maxValue)
            res += count(root.left, maxVal) + count(root.right, maxVal)
            return res
            
        return count(root, root.val)