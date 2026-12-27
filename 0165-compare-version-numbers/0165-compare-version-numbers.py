class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = version1.split(".")
        v2 = version2.split(".")
        m, n = len(v1), len(v2)

        for i in range(max(m, n)):
            num1 = int(v1[i]) if i < m else 0
            num2 = int(v2[i]) if i < n else 0

            if num1 < num2:
                return -1
            if num1 > num2:
                return 1

        return 0
