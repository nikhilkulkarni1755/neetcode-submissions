class Solution:
    def isValid(self, s: str) -> bool:
        res = []

        for i in range(len(s)):
            if s[i] == '{' or s[i] == '(' or s[i] == '[':
                res.append(s[i])
            else:
                if res:
                    val = res.pop()
                    if s[i] == "}" and val != "{" or s[i] == "]" and val != "[" or s[i] == ")" and val != "(":
                        return False
                else:
                    return False

        # return True
        if res:
            return False
        else:
            return True
                