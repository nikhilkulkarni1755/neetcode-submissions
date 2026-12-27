class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        # result = left
        
        # for i in range(left, right + 1):
        #     result &= i

        # return result

        cut = 0

        while left != right:
            left >>= 1
            right >>= 1

            cut += 1

        return left << cut
