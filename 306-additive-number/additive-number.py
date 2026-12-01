class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        for i in range(1, n // 2 + 1):
            if num[0] == '0' and i > 1:
                break
            for j in range(i + 1, n):
                if n - j < max(i, j - i):
                    break
                if num[i] == '0' and j - i > 1:
                    break

                prev1 = int(num[:i])
                prev2 = int(num[i:j])
                k = j

                while k < n:
                    nxt = prev1 + prev2
                    nxt_str = str(nxt)
                    if not num.startswith(nxt_str, k):
                        break
                    k += len(nxt_str)
                    prev1, prev2 = prev2, nxt

                if k == n:
                    return True

        return False