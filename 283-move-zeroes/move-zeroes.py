class Solution(object):
    def moveZeroes(self, nums):
        for x in nums:
            if x == 0:
                nums.remove(x)
                nums.append(x)
        

        
        