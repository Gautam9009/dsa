class Solution(object):
    def findDisappearedNumbers(self, nums):
        x = set(nums)
        a = []
        for i in range(1,len(nums)+1):
            if i not in x:
                a.append(i)
        return a
