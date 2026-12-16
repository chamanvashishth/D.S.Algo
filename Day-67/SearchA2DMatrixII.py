from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row = 0
        col = n - 1

        while row < m and col >= 0:
            value = matrix[row][col]

            if value == target:
                return True

            if value > target:
                col -= 1
            else:
                row += 1

        return False
