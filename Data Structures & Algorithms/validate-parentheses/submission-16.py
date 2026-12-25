class Solution:
    def isValid(self, s: str) -> bool:
        # stack

        stack = []
        # {"(": ")"}
        lookup = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for p in s:
            if p == '(' or p == '[' or p == '{':
                stack.append(p)

            else:
                if not stack or stack.pop() != lookup[p]:
                        return False
                # if p == ')':
                #     # if not stack or stack.pop() != '(':
                #     if not stack or stack.pop() != lookup[p]:
                #         return False
                # if p == '}':
                #     # if not stack or stack.pop() != '{':
                #     if not stack or stack.pop() != lookup[p]:
                #         return False
                # if p == ']':
                #     # if not stack or stack.pop() != '[':
                #     if not stack or stack.pop() != lookup[p]:
                #         return False
        if stack:
            return False
        else:
            return True