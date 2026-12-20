class Solution(object):
    def runningSum(self, nums):
        a = []
        count = 0
        for i in nums:
            count += i
            a.append(count)
        return a