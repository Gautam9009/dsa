class Solution(object):
    def majorityElement(self, nums):
        a = len(nums) / 3
        d = []
        freq = {}

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for i in freq:
            if freq[i] > a:
                d.append(i)

        return d