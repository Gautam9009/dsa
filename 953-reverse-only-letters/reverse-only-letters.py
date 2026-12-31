class Solution(object):
    def reverseOnlyLetters(self, s):
        alpha = []
        for i in s:
            if (i >= "a" and i <= "z") or (i >= "A" and i <= "Z"):
                alpha.append(i)
        alpha = alpha[::-1]

        new = list(s)
        j = 0
        for i in range(len(new)):
            if (new[i] >= "a" and new[i] <= "z") or (new[i] >= "A" and new[i] <= "Z"):
                new[i] = alpha[j]
                j +=1
        return "".join(new)

