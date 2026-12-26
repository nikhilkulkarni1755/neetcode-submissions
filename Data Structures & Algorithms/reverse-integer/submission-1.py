class Solution:
    def reverse(self, x: int) -> int:
        isNegative = False
        
        if x < 0:
            isNegative = True
            x *= -1

        curr = str(x)
        # print(curr)
        # print(curr[::-1])

        finalRes = int(curr[::-1])
        # print(finalRes)

        if finalRes > 2147483647 or finalRes < -2147483648:
            return 0
        else:
            return finalRes if not isNegative else (finalRes * -1)
        
            