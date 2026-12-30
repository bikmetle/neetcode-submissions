class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        left_list_index, right_list_index = 0, len(matrix)-1

        while left_list_index <= right_list_index:
            middle_list_index = (right_list_index+left_list_index)//2
            middle_list = matrix[middle_list_index]
            if middle_list[0] <= target and middle_list[-1] >= target:
                left, right = 0, len(middle_list)
                while left <= right:
                    middle = (right+left)//2
                    if middle_list[middle] > target:
                        right = middle -1
                    elif middle_list[middle] < target:
                        left = middle +1
                    else:
                        return True
                return False

            elif middle_list[-1] < target:
                left_list_index = middle_list_index + 1
            elif middle_list[0] > target:
                right_list_index = middle_list_index -1

        return False
