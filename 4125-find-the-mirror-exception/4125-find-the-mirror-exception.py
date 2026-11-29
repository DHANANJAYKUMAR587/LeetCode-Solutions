class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums=list(set(nums))
        for i in nums:
            a=str(i)[::-1]
            if int(a) not in nums:
                return i
        return -1