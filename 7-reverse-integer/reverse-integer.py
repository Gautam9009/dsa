class Solution(object):
    def reverse(self, x):

        sign = ''
        x = str(x)

        if x[0] == "-":
            sign = "-"
            x = x[-1:0:-1]

        else:
            x = x[::-1]

        res = sign + x

        if len(x) == 10:
            if sign == "-" and x > "2147483648":
                return 0
            if sign != "-" and x > "2147483647":
                return 0
        return int(res)