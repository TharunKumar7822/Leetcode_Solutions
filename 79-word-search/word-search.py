from collections import Counter

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        L = len(word)

        # Quick pruning 1: not enough cells in the grid
        if L > m * n:
            return False

        # Quick pruning 2: grid lacks enough copies of some letter
        board_count = Counter(ch for row in board for ch in row)
        word_count = Counter(word)
        for ch, need in word_count.items():
            if board_count[ch] < need:
                return False

        # Quick pruning 3: start DFS from the rarer end of word
        if board_count[word[0]] > board_count[word[-1]]:
            word = word[::-1]

        def dfs(r: int, c: int, idx: int) -> bool:
            if board[r][c] != word[idx]:
                return False
            if idx == L - 1:
                return True

            tmp = board[r][c]
            board[r][c] = "#"  # Mark current cell as visited

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] != "#":
                    if dfs(nr, nc, idx + 1):
                        board[r][c] = tmp  # Restore grid before returning
                        return True

            board[r][c] = tmp  # Backtrack: free cell for other paths
            return False

        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True

        return False
