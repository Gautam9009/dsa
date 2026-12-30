class Solution(object):
    def kthDistinct(self, arr, k):
        a = []
        for i in range(len(arr)):
            if arr.count(arr[i]) <2:
                a.append(arr[i])
        if len(a) < k:
            return ""
        else:
            return a[k-1]      
        