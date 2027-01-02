class Solution(object):
    def removeDigit(self, number, digit):
        b = []
        for i, value in enumerate(number):
            if value == digit:
                b.append(i)
        values = []
        for i in b:
            new = list(number)
            new.pop(i)
            values.append(int("".join(new)))
        return str(max(values))
