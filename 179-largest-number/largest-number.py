from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        strs = [str(num) for num in nums]

        def compare(a: str, b: str) -> int:
            if a + b > b + a:
                return -1  # Place a before b
            if a + b < b + a:
                return 1   # Place b before a
            return 0

        strs.sort(key=cmp_to_key(compare))

        # Edge case: all zeros (e.g., [0, 0] -> "0", not "00")
        if strs[0] == "0":
            return "0"

        return "".join(strs)
