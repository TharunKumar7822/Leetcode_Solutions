class Solution:
    def addBinary(self, a: str, b: str) -> str:

        if a == "0" and b == "0":
            return "0"
        m = len(a)-1
        n = len(b)-1
        res = []*(m+n)
        c = 0
    

        while m >= 0 or n >= 0 or c:
            total = c
            
            if m >= 0:
                total += int(a[m])
                m = m - 1
            if n >= 0:
                total += int(b[n])
                n = n - 1

            c = total // 2
            total = total % 2
            res.append(total)


            

        return "".join(map(str,res[::-1]))