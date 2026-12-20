class Solution(object):
    def containsDuplicate(self, nums):
        noduplicate = set(nums)
        return len(noduplicate) != len(nums)