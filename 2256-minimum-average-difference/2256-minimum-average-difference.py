class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        total=sum(nums)
        ans=[]
        left=0
        for i in range(n):
            left+=nums[i]
            first=left//(i+1)
            if i==n-1:
                ans.append(first)
            else:
                last=(total-left)//(n-i-1)
                ans.append(abs(first-last))
        minimum=min(ans)
        for i in range(len(ans)):
            if ans[i]==minimum:
                return i