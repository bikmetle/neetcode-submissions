class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            if len(row) != len(set(row)):
                return False

        for i in range(len(row)):
            column = [r[i] for r in board]
            if len(column) != len(set(column)):
                return False

        for i in range(0, len(row), 3):
            rows = [r[i:i+3] for r in board]
            for j in range(0, len(row), 3):
                if len(rows[j:j+9]) != len(set(rows[j:j+9])):
                    return False

        return True
