class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k == len(num):
            return "0"

        stack = []

        for d in num:
            while k > 0 and stack and stack[-1] > d:
                stack.pop()
                k -= 1
            stack.append(d)

        # If removals remain (digits were non-decreasing), drop from the right
        if k > 0:
            stack = stack[:-k]

        return "".join(stack).lstrip("0") or "0"
