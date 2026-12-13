class Solution(object):
    def containsDuplicate(self, nums):
        sorted = set(nums)
        if len(sorted) == len(nums):
            return False
        else:
            return True        