class Solution(object):
    def maximumWealth(self, accounts):
        Sum = 0

        for i in range(len(accounts)):
            subsum = 0
            for j in range(len(accounts[i])):
                subsum += accounts[i][j]
            if subsum > Sum:
                Sum = subsum
        return Sum
            