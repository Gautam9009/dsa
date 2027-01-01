class Solution(object):
    def isHappy(self, n):
        seen = set()

        while n != 1:
            if n in seen:
                return False

            seen.add(n)
            a = 0

            for i in str(n):
                a += int(i) * int(i)

            n = a

        return True