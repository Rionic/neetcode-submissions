class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        self.board = [['.' for _ in range(n)] for _ in range(n)]
        self.solutions = []
        cols = set()
        pos_diag = set()
        neg_diag = set()
        def solve(r):
            if r == n:
                string_board = []
                for row in self.board:
                    string_board.append(''.join(row))
                self.solutions.append(string_board.copy())
                return

            for c in range(n):
                if r + c in pos_diag or r - c in neg_diag or c in cols:
                    continue
                self.board[r][c] = 'Q'
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                solve(r + 1)
                self.board[r][c] = '.'
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)


        solve(0)
        return self.solutions