class Solution:
    def isValid(self, s: str) -> bool:
        # stack

        stack = []
        # {"(": ")"}
        # lookup = {
        #     ")": "(",
        #     "]": "[",
        #     "}": "{"
        # }

        lookup = {
            "(": ")",
            "[": "]",
            "{": "}"
        }


        for p in s:
            # if p == '(' or p == '[' or p == '{':
            if p in lookup:
                stack.append(p)

            else:
                # if not stack or stack.pop() != lookup[p]:
                if not stack or lookup[stack.pop()] != p:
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
        return len(stack) == 0
            # return False
        # else:
        #     return True