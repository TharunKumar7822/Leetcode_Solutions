class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        secret_cnt = [0] * 10
        guess_cnt = [0] * 10

        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                secret_cnt[int(s)] += 1
                guess_cnt[int(g)] += 1

        cows = sum(min(sc, gc) for sc, gc in zip(secret_cnt, guess_cnt))
        return f"{bulls}A{cows}B"