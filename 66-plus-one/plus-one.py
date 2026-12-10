class Solution(object):
    def plusOne(self, digits):
        a = ""
        for i in digits:
            a += str(i)
        
        a = str(int(a)+ 1)
        digits =[]
        for x in a:
            digits.append(int(x))
        return digits


    
        
        
