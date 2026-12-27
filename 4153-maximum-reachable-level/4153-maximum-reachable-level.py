class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        l=0
        while x<70:
            if l+fastRate<=t:
                x+=1
                l+=fastRate
            else:
                break
        while x<100:
            if l+slowRate<=t:
                x+=1
                l+=slowRate
            else:
                break
        return x