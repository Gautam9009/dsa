class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        k = 0
        for x in nums:
            if x==1:
                count +=1
                k =max(k,count)
            else:
                count =0
        return k

        