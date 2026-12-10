class Solution(object):
    def removeDuplicates(self, nums):
        num = []

        for x in nums:
            if x not in num:
                num.append(x)

        k = len(num)

        for i in range(k):
            nums[i] = num[i]

        return k