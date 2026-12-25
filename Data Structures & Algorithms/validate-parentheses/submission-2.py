class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in s:
            if i == '(' or i == '[' or i == '{':
                stack.append(i)
            else:
                if stack:
                    val = stack.pop()
                    if val == '(' and i != ')':
                        return False
                    if val == '{' and i != '}':
                        return False
                    if val == '[' and i != ']':
                        return False
                else:
                    return False
        if stack:
            return False
        else:
            return True