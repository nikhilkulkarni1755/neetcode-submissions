# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        

        # def checkNodes(root) -> int:
        def checkNodes(root):
            # base case
            if root is None:
                return [True, 0]
            elif root.left is None and root.right is None:
                return [True, 1]
            else:
                # recursive call
                # either the left or the right is not null
                left = checkNodes(root.left)
                right = checkNodes(root.right)
                diff = (abs(left[1] - right[1]) <= 1) 
                balanced = left[0] and right[0] and diff
                return [balanced, 1 + max(left[1], right[1])]
            

        # self.checkNodes(root)
        if root == None:
            return True
        else:
            return checkNodes(root)[0]
            # left = checkNodes(root.left)
            # right = checkNodes(root.right)
            # print(f"left: {left}")
            # print(f"right: {right}")

        # if left - right == 1 or left - right == 0 or left - right == -1:
        #     return True
        # else:
        #     return False
        