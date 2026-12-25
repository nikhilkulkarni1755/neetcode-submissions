class Solution:
    def reverseBits(self, n: int) -> int:
        # get the bits first
        binary = ""

        for i in range(32):
            # 1 >> i checks the number at the index
            if n & (1 << i):
                binary += "1"
            else:
                binary += "0"
        # 

        result = 0

        for i in range(31, -1, -1):
            # print(31-i)
            if binary[i] == "1":
                result += pow(2,31-i)

        return result
            

