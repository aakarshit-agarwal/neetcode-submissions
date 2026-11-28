class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix)

        while top < bottom:
            mid = (top + bottom ) // 2
            if matrix[mid][0] > target:
                bottom = mid
            else:
                top = mid + 1
        
        if top - 1 < 0 or top - 1 >= len(matrix):
            return False
        
        left = 0
        right = len(matrix[0])

        while left < right:
            mid = (left + right) // 2
            if matrix[top-1][mid] >= target:
                right = mid
            else:
                left = mid + 1
        
        if left < len(matrix[0]) and matrix[top-1][left] == target:
            return True
        
        return False
