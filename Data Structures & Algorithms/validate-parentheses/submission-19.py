class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        lookup = {
            "(": ")",
            "[": "]",
            "{": "}"
        }


        for p in s:
            if p in lookup:
                stack.append(p)

            else:
                if not stack or lookup[stack.pop()] != p:
                    return False
        return len(stack) == 0
        # {"(": ")"}
        # lookup = {
        #     ")": "(",
        #     "]": "[",
        #     "}": "{"
        # }

        
            # if p == '(' or p == '[' or p == '{':
            
                # if not stack or stack.pop() != lookup[p]:
                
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
        
            # return False
        # else:
        #     return True