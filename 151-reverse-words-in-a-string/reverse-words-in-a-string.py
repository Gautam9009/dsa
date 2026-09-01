class Solution(object):
    def reverseWords(self, s):
        a = list 
        a = s.split()
        a = a[::-1]
        a = " ".join(a)
        return a