class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        low = 0
        high = (rows*cols)-1
        while low <= high:
            m = (low+high) // 2
            # not a[mid]
            # we need row number and column number
            row = m // cols
            col = m % cols
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                low = m + 1
            else:
                high = m - 1
        return False
