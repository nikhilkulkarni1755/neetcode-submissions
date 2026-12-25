class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return False
        if len(s) == 0:
            return True
        
        l, r = 0, len(s)-1
        s = s.lower()

        while l <= r:
            if not s[l].isalnum():
                l+=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
            if s[l] != s[r]:
                return False
            l+=1
            r-=1
            # if (int(ord(s[l])) >= 97 and int(ord(s[l])) <= 122) or (int(ord(s[l])) >= 65 and int(ord(s[l])) <= 90):
            #     if (int(ord(s[r])) >= 97 and int(ord(s[r])) <= 122) or (int(ord(s[r])) >= 65 and int(ord(s[r])) <= 90):
            #         # compare since both are alphanumeric
            #         if s[l] != s[r]:
            #             return False
            #         l+=1
            #         r-=1
            #     else:
            #         r-=1
            # else:
            #     l+=1
        return True