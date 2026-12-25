class Solution:
    def productExceptSelf(self, n: List[int]) -> List[int]:
        prefix = [1] * len(n)

        curr = 1
        for i in range(1,len(n)):
            curr = curr * n[i-1]
            print(curr)
            prefix[i] = curr

        suffix = [1] * len(n)
        curr = 1
        for i in range(len(n)-2, -1, -1):
            curr = curr * n[i+1]
            print(curr)
            suffix[i] = curr

        result = []
        for i in range(len(n)):
            result.append(prefix[i] * suffix[i])

        return result