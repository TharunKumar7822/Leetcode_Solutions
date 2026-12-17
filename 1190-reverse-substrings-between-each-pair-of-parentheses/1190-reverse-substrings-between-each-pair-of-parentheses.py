class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        stack = []
        pair = [0] * n

        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            elif ch == ")":
                j = stack.pop()
                pair[i] = j
                pair[j] = i

        res = []
        i, direction = 0, 1
        while i < n:
            if s[i] in "()":
                i = pair[i]
                direction = -direction
            else:
                res.append(s[i])
            i += direction

        return "".join(res)
