class Solution(object):
    def singleNumber(self, nums):
        w =[]
        for i in nums:
            if nums.count(i) ==1:
                w.append(i) 
        return w
        