class Solution(object):
    def findKDistantIndices(self, nums, key, k):
        """
        :type nums: List[int]
        :type key: int
        :type k: int
        :rtype: List[int]
        """
        ans=[]
        A=[]
        for i in range(len(nums)):
            if nums[i]==key:
                ans.append(i)
        for i in ans:
            for j in range(len(nums)):
                if abs(i-j)<=k:
                    A.append(j)
        return sorted(list(set(A)))