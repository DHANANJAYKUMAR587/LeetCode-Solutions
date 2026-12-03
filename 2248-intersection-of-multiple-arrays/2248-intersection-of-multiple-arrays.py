class Solution(object):
    def intersection(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: List[int]
        """
        ans=[]
        c=0
        for i in range(len(nums)):
            c+=1
            for j in range(len(nums[i])):
                ans.append(nums[i][j])
        d={}
        for i in ans:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        result=[]
        for key,val in d.items():
            if val==c:
                result.append(key)
        return sorted(result)