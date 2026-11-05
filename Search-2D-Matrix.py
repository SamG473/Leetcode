class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row = len(matrix)
        cols = len(matrix[0])
        start = 0 
        end = row * cols - 1
        

        while start <= end:

            mid = (start + end) // 2

            mid_row = mid // cols
            mid_col = mid % cols
            
            if matrix[mid_row][mid_col] < target: 
                start = mid + 1
            elif  matrix[mid_row][mid_col] > target: 
                end = mid - 1
            else: 
                return True
        return False



