
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        row_set=defaultdict(set)
        col_set=defaultdict(set)
        box_set=defaultdict(set)
        
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col]==".":
                    continue
                # row_curr_set = row_set.get(row,set())
                # col_curr_set = col_set.get(col,set())
                # box_curr_set = box_set.get((row//3,col//3),set())

                if board[row][col] in  row_set[row] or board[row][col] in col_set[col] or board[row][col] in box_set[(row//3,col//3)]:
                    return False
                
                row_set[row].add(board[row][col])
                col_set[col].add(board[row][col])
                box_set[(row//3,col//3)].add(board[row][col])
                #print(row,col, ":", row_curr_set)
        return True

