class Solution(object):
    def mostFrequent(self, nums, key):
        """
        :type nums: List[int]
        :type key: int
        :rtype: int
        """
        ans=[]
        for i in range(len(nums)-1):
            if nums[i]==key:
                ans.append(nums[i+1])
        d={}
        for i in ans:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        a=max(d.values())
        for key,val in d.items():
            if val==a:
                return key
        return -1