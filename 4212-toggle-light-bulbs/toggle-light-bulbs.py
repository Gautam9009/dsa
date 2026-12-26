class Solution(object):
    def toggleLightBulbs(self, bulbs):
        a = [ ]
        for i in range(len(bulbs)):
            if bulbs[i] not in a:
                a.append(bulbs[i])
            else:
                a.remove(bulbs[i])
        a.sort()
        return a
        