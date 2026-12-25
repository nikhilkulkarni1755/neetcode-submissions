class Solution:

    def countBits(self, n: int) -> List[int]:

        def numOneBits(n: int) -> int:
            res = 0

            while n > 0:
                res += (n % 2)
                n >>= 1

            return res

        res = []

        for i in range(0, n+1):
            res.append(numOneBits(i))

        return res