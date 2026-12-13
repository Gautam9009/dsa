class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        dic = {}

        for i in range(len(nums)):
            if nums[i] in dic:
                j = dic.get(nums[i])
                if abs(i-j) <= k:
                    return True
            
            dic.update({nums[i]:i})
        return False

