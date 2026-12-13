class Solution(object):
    def majorityElement(self, nums):
        a = len(nums)/2

        b = set(nums)
        
        for i in b:
            if nums.count(i) > a:
                return i 
