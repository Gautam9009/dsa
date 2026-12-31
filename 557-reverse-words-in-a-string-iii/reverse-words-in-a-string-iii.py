class Solution(object):
    def reverseWords(self, s):
        a  = []
        a = s.split(" ")
        b = []
        for i in a:
            b.append(i[::-1])    
        return " ".join(b)

        