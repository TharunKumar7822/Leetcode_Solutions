class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 =="0":
            return "0"

        m,n = len(num1),len(num2)
        res = [0]*(m+n)
        zero = ord("0")

        for i in range(m-1,-1,-1):
            d1 = (ord(num1[i]) - zero)
            for j in range(n-1,-1,-1):
                d2 = (ord(num2[j])-zero)

                total = d1*d2+res[i+j+1]
                res[i+j+1] = total % 10
                res[i+j] += total // 10

        if res[0] == 0:
            start = 1
        else:
            start = 0

        return "".join(chr(d+zero) for d in res[start:])
