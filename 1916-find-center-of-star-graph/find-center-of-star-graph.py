class Solution(object):
    def findCenter(self, edges):
        a,b = edges[0]
        if a in edges[1]:
            return a
        else:
            return b     
