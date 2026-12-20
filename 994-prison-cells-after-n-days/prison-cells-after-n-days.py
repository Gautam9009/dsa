class Solution(object):
    def prisonAfterNDays(self, cells, n):
        if n>=14:
            n = n%14 +14 
        for j in range(n):
            newcells = cells[:]
            for i in range(1,len(cells)-1):
                if newcells[i+1] == newcells[i-1]:
                    cells[i] = 1
                else:
                    cells[i] = 0
            cells[0] = 0
            cells[-1] = 0
        return cells            

