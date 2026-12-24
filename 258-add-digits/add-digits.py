class Solution(object):
    def addDigits(self, num):
        while num >= 10:
            a = num
            total = 0

            while a > 0:
                total += a % 10
                a = a // 10

            num = total

        return num