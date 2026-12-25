class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(stack, openP, closedP):
            if openP == closedP == n:
                res.append("".join(stack))
                return
            if openP < n:
                stack.append("(")
                dfs(stack, openP + 1, closedP)
                stack.pop()
            if closedP < openP:
                stack.append(")")
                dfs(stack, openP, closedP + 1)
                stack.pop()
        dfs([], 0, 0)
        return res