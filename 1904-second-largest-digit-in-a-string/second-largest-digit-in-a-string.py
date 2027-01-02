class Solution(object):
    def secondHighest(self, s):
        a = ["1","2","3","4","5","6","7","8","9","0"]
        b = []
        for i in s:
            if i in a:
                b.append(int(i))
        b = list(set(b))
        b.sort()
        if len(b) > 1:
            return b[-2]
        elif len(b) == 1:
            return -1
        else:
            return -1        