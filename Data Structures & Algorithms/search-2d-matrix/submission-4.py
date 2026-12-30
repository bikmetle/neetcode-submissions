class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        columns = len(matrix[0])
        total_items = rows*columns

        left = 0
        right = total_items - 1

        while left <= right:
            middle = (right+left)//2
            i = middle // columns
            j = middle % columns

            middle_number = matrix[i][j]
            if target > middle_number:
                left = middle + 1

            elif target < middle_number:
                right = middle -1

            else:
                return True

        return False
