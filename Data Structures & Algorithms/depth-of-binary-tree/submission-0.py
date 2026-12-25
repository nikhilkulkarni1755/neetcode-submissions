# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    # O log n
    # O n

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # base case
            if root == None:
                return 0
            elif root.left == None and root.right == None:
                return 1
        # recursive call
            else:
                left = 1 + self.maxDepth(root.left) # 1
                right = 1 + self.maxDepth(root.right)
                return max(left, right)

    # def maxDepthRec(self, root: Optional[TreeNode], highestNumber: int) -> int: