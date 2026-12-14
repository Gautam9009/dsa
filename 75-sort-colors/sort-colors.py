class Solution(object):
    def sortColors(self, nums):
        a = 0
        b = 0
        c = 0
        for i in nums:
            if i == 0:
                a +=1
            if i == 1:
                b += 1
            if i == 2:
                c += 1
        nums[:] = [0] * a + [1] * b + [2] * c
        
        