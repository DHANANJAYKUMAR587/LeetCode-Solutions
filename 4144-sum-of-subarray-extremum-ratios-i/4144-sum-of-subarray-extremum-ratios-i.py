class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """
        ans=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)+1):
                a=nums[i:j]
                Max=max(a)
                Min=min(a)
                ans+=(float(Max)/Min)
        return ans