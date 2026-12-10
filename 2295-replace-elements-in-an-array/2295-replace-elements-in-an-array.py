class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        # for i in range(len(operations)):
        #     old=operations[i][0]
        #     new=operations[i][1]
        #     idx=nums.index(old)
        #     nums[idx]=new
        # return nums
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for old , new in operations:
            idx=d[old]
            nums[idx]=new
            d[new]=idx
            del d[old]
        return nums