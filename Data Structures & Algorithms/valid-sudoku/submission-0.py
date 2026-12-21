class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # for rows in range(9):
        #     tested_row = set()
        #     for elm in range(9):
        #         if elm == ".":
        #             continue
        #         if elm not in tested_row:
        #             tested_row.add(elm)
        #         else:
        #             return False

        # for col in range(9):
        #     tested_col = set()
        #     for elm in range(9):
        #         if elm == ".":
        #                 continue 
        #         if board[col][elm] not in tested_col:
        #                 tested_col.add(elm)
        #         else:
        #             return False

        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rows[r] or 
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r // 3, c // 3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r // 3, c // 3)].add(board[r][c])
        return True





