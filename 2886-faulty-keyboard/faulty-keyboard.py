class Solution(object):
    def finalString(self, s):
        String = ""
        for letter in s:
            if letter == "i":
                String = String[::-1]
            else:
                String += letter
        return String    
            