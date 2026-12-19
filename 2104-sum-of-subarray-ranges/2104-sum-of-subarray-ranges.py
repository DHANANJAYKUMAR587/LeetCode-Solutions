class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans=0
        n=len(nums)
        for i in range(n):
            Max=nums[i]
            Min=nums[i]
            for j in range(i,n):
                Max=max(Max,nums[j])
                Min=min(Min,nums[j])
                ans+=(Max-Min)
        return ans