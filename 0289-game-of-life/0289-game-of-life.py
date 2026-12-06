from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])

        for r in range(m):
            for c in range(n):
                live = 0
                for nr in range(max(0, r - 1), min(m, r + 2)):
                    for nc in range(max(0, c - 1), min(n, c + 2)):
                        if (nr != r or nc != c) and board[nr][nc] in (1, 2):
                            live += 1

                if board[r][c] == 1 and (live < 2 or live > 3):
                    board[r][c] = 2
                elif board[r][c] == 0 and live == 3:
                    board[r][c] = 3

        for r in range(m):
            for c in range(n):
                board[r][c] %= 2