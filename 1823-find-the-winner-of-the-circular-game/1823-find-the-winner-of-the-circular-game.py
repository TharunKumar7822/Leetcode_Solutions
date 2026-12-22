class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        winner = 0  # 0-indexed survivor for a circle of size 1

        for i in range(2, n + 1):
            winner = (winner + k) % i

        return winner + 1  # Convert back to 1-indexed
