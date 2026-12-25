class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        # 65 to 90 for capital letters
        # 97 to 122 for lowercase letters
        s = s.lower()

        while l <= r:
            if not s[l].isalnum():
                print("left")
                print(s[l])
                l+=1
                continue
            if not s[r].isalnum():
                print("r")
                print(s[r])
                r-=1
                continue
            if s[l] != s[r]:
                return False
            l+=1
            r-=1
        return True