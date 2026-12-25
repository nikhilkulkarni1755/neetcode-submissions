class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == "(" or c == "{" or c == "[":
                stack.append(c)
            else:
                if stack:
                    if c == ")" and stack[-1]!= "(":
                        return False
                    if c == "}" and stack[-1]!= "{":
                        return False
                    if c == "]" and stack[-1]!= "[":
                        return False
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        else:
            return True