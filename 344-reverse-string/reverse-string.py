class Solution(object):
    def reverseString(self, s):
        a = s[::-1]
        s[:] = a
        return s