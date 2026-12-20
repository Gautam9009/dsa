class Solution(object):
    def subArrayRanges(self, nums):
        
        ans = 0
        
        for i in range(len(nums)):
            Min =nums[i]
            Max = nums[i]    
            
            for j in range(i,len(nums)):
                Max = max(Max,nums[j])
                Min = min(Min,nums[j])
                ans += Max -Min
        
        return ans 