class Solution(object):
    def replaceDigits(self, s):
        s =list(s)
        for i in range(1,len(s),2):
           a = i-1
           b = ord(s[a]) + int(s[i])
           c = chr(b)
           s[i] = c
        
        x = ""
        for i in s:
            x =x+i
        return x

            