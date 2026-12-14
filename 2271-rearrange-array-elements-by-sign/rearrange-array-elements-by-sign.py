class Solution(object):
    def rearrangeArray(self, nums):
        a = []
        b = []
        num = []
        
        for i in nums:
            if i > 0:
                a.append(i)
            else:
                b.append(i)
        
        for i in range(len(a)):
            num.append(a[i])
            num.append(b[i])

        return num    


            
