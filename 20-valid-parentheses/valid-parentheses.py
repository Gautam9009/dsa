class Solution(object):
    def isValid(self, s):
        b = bool()
        a = list()

        for i in range(len(s)):

            if s[i] == "(" or s[i] == "[" or s[i] == "{" :
                a.append(s[i])

            if s[i] == ")":
                if len(a) != 0 and a[-1] == "(":
                    a.pop()
                else:
                    return False

            elif s[i] == "]":
                if len(a) != 0 and a[-1] == "[":
                    a.pop()
                else:
                    return False

            elif s[i] == "}":
                if len(a) != 0 and a[-1] == "{":
                    a.pop()
                else:
                    return False

        return len(a) == 0
        