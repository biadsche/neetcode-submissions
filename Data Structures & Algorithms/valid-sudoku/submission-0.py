class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #sprawdzenie rzedow
        for row in board:
            filtered_row = [x for x in row if x != '.']
            row_set = set(filtered_row)
            if len(row_set) != len(filtered_row):
                return False
        
        #sprawdzenie kolumn
        for col_idx in range(9):
            column = [row[col_idx] for row in board if row[col_idx] != '.']
            if len(column) != len(set(column)):
                return False
        
        #sprawdzanie kwadratow

        squares_dict = {}

        for row_idx in range(9):
            for col_idx in range(9):
                val = board[row_idx][col_idx]
                if val != '.':
                    square = (row_idx // 3) * 3 + (col_idx // 3)
                    if square not in squares_dict:
                        squares_dict[square] = []
                    if val in squares_dict[square]:
                        return False
                    squares_dict[square].append(val)
        return True
       
