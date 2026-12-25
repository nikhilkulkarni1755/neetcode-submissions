class Solution:
    def isValid(self, s: str) -> bool:
        vals = []

        # vals.pop()
        # vals.append()
        # vals[-1]


        for c in s:
            if c == '(' or c == '{' or c == '[':
                vals.append(c)
            else:
                if not vals: return False
                if c == ')' and vals[-1] == '(':
                    vals.pop()
                elif c == ']' and vals[-1] == '[':
                    vals.pop()
                elif c == '}' and vals[-1] == '{':
                    vals.pop()
                else:
                    return False

        if vals: return False
        else: return True