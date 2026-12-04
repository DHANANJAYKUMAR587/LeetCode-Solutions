class Solution(object):
    def findClosestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans=[]
        Min=float('inf')
        for i in nums:
            a=abs(0-i)
            if a<Min:
                Min=a
            ans.append([a,i])
        result=[]
        for i in ans:
            if i[0]==Min:
                result.append(i[1])
        Max=float('-inf')
        for i in result:
            if i>Max:
                Max=i
        return Max