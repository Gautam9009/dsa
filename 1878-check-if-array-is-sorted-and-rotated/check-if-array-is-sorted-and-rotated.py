class Solution(object):
    def check(self, nums):
        b = sorted(nums)
        for i in range(len(nums)):
            e = nums.pop(0)
            nums.append(e)
            if nums == b:
                return True
        return False    