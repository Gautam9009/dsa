class Solution(object):
    def reverseVowels(self, s):
        upvowels = ['a','e','i','o','u']
        downvowels = ['A','E','I','O','U']
        s = list(s)
        left = 0
        right = len(s) -1

        while left < right:
            
            
            while left < right and s[left] not in upvowels and s[left] not in downvowels :
                left += 1
            
            while left < right and s[right] not in upvowels and s[right] not in downvowels :
                right -= 1
            
            s[left],s[right] = s[right],s[left]

            left += 1
            right -= 1

        return "".join(s)

            