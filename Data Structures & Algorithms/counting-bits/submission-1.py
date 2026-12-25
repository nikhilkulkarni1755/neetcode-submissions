class Solution:
    def countBits(self, n: int) -> List[int]:

        def count(n):
            result = 0

            while n > 0:
                if n & 1:
                    result += 1
                n >>= 1

            return result
        result = []
        
        for i in range(0, n+1):
            result.append(count(i))

        return result

    