class Solution:
    def dailyTemperatures(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)

        sack = []

        for k, v in enumerate(nums):
            # val = (k, v)

            # print(val) 

            # if k > 0:
                # print("Stack head")
                # print(sack[-1][1])
                # print("Stack head end")

                # if sack:
            while sack and v > sack[-1][1]: # < v:
                resK, resV = sack.pop()
                res[resK] = k - resK

            sack.append((k, v))

        return res

