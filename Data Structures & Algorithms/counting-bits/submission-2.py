class Solution:
    
        
    def count1s(self, n: int):
        result = 0

        while n:
            if n & 1:
                result += 1
            
            n >>= 1

        return result

    def countBits(self, n: int) -> List[int]:
        result = []
        for i in range(0, n + 1):
            result.append(self.count1s(i))

        return result