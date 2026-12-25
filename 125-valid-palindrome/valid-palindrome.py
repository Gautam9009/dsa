class Solution(object):
    def isPalindrome(self, s):
        s = s.lower()
        a = ''
        for i in s:
            if ord(i) >= 97  and ord(i) <=122 or i.isdigit() :
                a+= i
        return a == a[::-1]