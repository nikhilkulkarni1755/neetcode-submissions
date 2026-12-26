class Solution:
    def getSum(self, a: int, b: int) -> int:
        # a XOR b = 

        # 1 XOR 0 = 1

        # 1 XOR 1 = 0

        # 0 XOR 0 = 0

        # 1 AND 0 = 0

        # 1 AND 1 = 1

        # 0 AND 0 = 0

        MASK = 0xFFFFFFFF

        a &= MASK
        b &= MASK

        result = []

        carryOver = 0

        for _ in range(32):
            bitA = a & 1
            bitB = b & 1

            currSum = bitA ^ bitB ^ carryOver
            carryOver = (bitA & bitB) | (carryOver & (bitA ^ bitB))

            result.insert(0, currSum)
            a >>= 1
            b >>= 1

        # while a > 0 and b > 0:
            
        #     carryOver = a & b
            
        #     currSum = carryOver | (a ^ b)

        #     result.insert(0, currSum)

        #     a >>= 1
        #     b >>= 1

        # while a > 0:
        #     # continue traversing a alone
        #     if a & 1:
        #         result.insert(0,1)
        #     else:
        #         result.insert(0,0)
        #     a >>= 1

        
        # while b > 0:
        #     # continue traversing b alone
        #     if b & 1:
        #         result.insert(0,1)
        #     else:
        #         result.insert(0,0)
        #     b >>= 1

        # res = 0

        # print(result)

        # for i in range(len(result)-1, -1, -1):
        #     if result[i] == 1:
        #         res += pow(2,i)

        # return res

        res = 0
        power = 0

        for i in range(len(result)-1, -1, -1):
            if result[i] == 1:
                res += pow(2,power)
            power += 1

        if result[0] == 1:
            return ~(res ^ MASK)

        return res


