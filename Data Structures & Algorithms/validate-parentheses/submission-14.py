class Solution:
    def isValid(self, s: str) -> bool:
        # stack

        stack = []
        # {"(": ")"}

        for p in s:
            if p == '(' or p == '[' or p == '{':
                stack.append(p)

            else:
                if p == ')':
                    if not stack or stack.pop() != '(':
                        return False
                if p == '}':
                    if not stack or stack.pop() != '{':
                        return False
                    # popped = stack.pop()
                    # if popped != '{':
                    #     return False
                if p == ']':
                    if not stack or stack.pop() != '[':
                        return False
                    # popped = stack.pop()
                    # if popped != '[':
                    #     return False
        if stack:
            return False
        else:
            return True