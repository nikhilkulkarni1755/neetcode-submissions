# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # a lot of calculating the max val

        # with or without the root

        # maxValue = 0
        # maxValue = root.val
        res = [root.val]

        def dfs(root):
            if root is None:
                return 0
            
            left = dfs(root.left)
            right = dfs(root.right)

            maxLeft = max(0, left)
            maxRight = max(0, right)

            total = root.val + maxLeft + maxRight

            # if total > res:
                # self.maxValue = total
            res[0] = max(res[0], total)
            return root.val + max(maxLeft, maxRight)

        dfs(root)

        return res[0]


