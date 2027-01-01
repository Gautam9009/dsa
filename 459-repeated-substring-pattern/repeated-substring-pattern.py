class Solution(object):
    def repeatedSubstringPattern(self, s):
        for i in range(len(s)):
            sub = s[:i]
            if sub in s:
                a = s.count(sub)
                if len(sub) * a == len(s):
                    return True
        return False
        