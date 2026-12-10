class Solution(object):
    def longestCommonPrefix(self, strs):
        w = []

        if not strs:
            return ""

        for chars in zip(*strs):
            if all(x == chars[0] for x in chars):
                w.append(chars[0])
            else:
                break

        result = "".join(w)
        return result