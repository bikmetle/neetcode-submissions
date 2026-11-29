class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                
                if cell == '.':
                    continue
                
                if (
                    cell in rows[r] or
                    cell in columns[c] or 
                    cell in squares[(r//3,c//3)]
                ):
                    return False

                rows[r].add(cell)
                columns[c].add(cell)
                squares[(r//3,c//3)].add(cell)

        return True
