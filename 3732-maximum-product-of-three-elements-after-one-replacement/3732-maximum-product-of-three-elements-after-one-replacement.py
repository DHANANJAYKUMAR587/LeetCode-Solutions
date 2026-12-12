class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a = []
        for i in nums:
            a.append(abs(i))
        b = max(a)    
        a.remove(b)
        c = max(a)    
        return b*c*100000