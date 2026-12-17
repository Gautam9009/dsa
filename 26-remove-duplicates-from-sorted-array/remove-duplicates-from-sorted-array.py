class Solution(object):
    def removeDuplicates(self, nums):
        num =set(nums)
        num = sorted(num)
        nums [:] = num
        return len(num)
