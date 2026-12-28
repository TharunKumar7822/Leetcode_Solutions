class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark all positions illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Greedily cover each leftmost dark position with a radius-1 bulb
        active = 0
        covered_until = -1
        added = 0

        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2  # Place bulb at min(n - 1, i + 1) -> covers [i, i + 2]

        return added
