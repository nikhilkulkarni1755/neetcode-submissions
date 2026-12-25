# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(root, r2):
            if root is None and r2 is None:
                return True
            if root is None:
                return False
            if r2 is None:
                return False
            if root.val == r2.val:
                # return self.isSameTree(root.left, r2.left) and self.isSameTree(root.right, r2.right) and True
                return isSameTree(root.left, r2.left) and isSameTree(root.right, r2.right) and True
            else:
                return False

        def subTree(root, r2) -> bool:
            if root is None and r2 is None:
                return True
            if r2 is None:
                return True
            if root is None:
                return False
            # return self.isSameTree(root, r2) or self.isSameTree(root.left, r2) or self.isSameTree(root.right, r2)
            return isSameTree(root, r2) or subTree(root.left, r2) or subTree(root.right, r2)


        return subTree(root, subRoot)