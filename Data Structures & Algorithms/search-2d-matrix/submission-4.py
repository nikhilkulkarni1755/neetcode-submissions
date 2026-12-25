class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        count = 0

        while count <= len(matrix)-1 and matrix[count][0] <= target:
            count += 1
        
        count -= 1
        print(count)
        l, r = 0, len(matrix[count]) - 1

        while l <= r:
            mid = (l + r) // 2
            if matrix[count][mid] < target:
                l = mid + 1
            elif matrix[count][mid] > target:
                r = mid - 1
            else:
                return True
        
        return False