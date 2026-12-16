class Solution(object):
    def maxScoreIndices(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # ans=[]
        # for i in range(len(nums)+1):
        #     left=nums[:i]
        #     right=nums[i:]
        #     s=left.count(0)
        #     l=right.count(1)
        #     ans.append(s+l)
        # l=max(ans)
        # result=[]
        # for i in range(len(ans)):
        #     if ans[i]==l:
        #         result.append(i)
        # return result
        ans=[]
        s=0
        l=nums.count(1)
        ans.append(s+l)
        for i in range(len(nums)):
            if nums[i]==0:
                s+=1
            else:
                l-=1
            ans.append(s+l)
        m=max(ans)
        result=[]
        for i in range(len(ans)):
            if ans[i]==m:
                result.append(i)
        return result