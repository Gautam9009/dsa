class Solution(object):
    def checkString(self, s):
        a = s.count("a")
        b = s.count("b")

        AA = ("a" * a)
        BB = ("b" * b)

        return AA + BB == s
        