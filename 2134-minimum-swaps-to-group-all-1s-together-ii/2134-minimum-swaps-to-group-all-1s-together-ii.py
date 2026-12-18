class Solution(object):
    def minSwaps(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        k=nums.count(1)
        if k==0:
            return 0
        else:
            n=len(nums)
            count=sum(nums[:k])
            maxi=count
            for i in range(k,len(nums)+k-1):
                count+=nums[i%n]-nums[(i-k)%n]
                maxi=max(maxi,count)
            return k-maxi