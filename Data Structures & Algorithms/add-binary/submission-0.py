class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a = a[::-1]
        b = b[::-1]
        carryOver = 0

        index1, index2 = 0, 0

        result = []

        while carryOver > 0 or index1 < len(a) or index2 < len(b):
            currSum = 0
            
            if carryOver > 0:
                currSum += 1
                carryOver = 0

            if index1 < len(a) and a[index1] == "1":
                currSum += 1
            if index2 < len(b) and b[index2] == "1":
                currSum += 1

            # currSum can be 0, 1, 2, 3
            if currSum == 3:
                result.append("1")
                carryOver = 1
            elif currSum == 2:
                result.append("0")
                carryOver = 1
            else:
                result.append(f"{currSum}")
                carryOver = 0

            index1 += 1
            index2 += 1


        return "".join(result[::-1])