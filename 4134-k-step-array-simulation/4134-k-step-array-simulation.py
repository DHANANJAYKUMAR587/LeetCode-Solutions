class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        while k>0:
            arr=nums[:]
            for i in range(len(nums)):
                if i==0:
                    if nums[i]<=nums[i+1]:
                        arr[i]=nums[i]-1
                elif i==len(nums)-1:
                    if nums[i]>nums[i-1]:
                        arr[i]=nums[i]+1
                else:
                    if nums[i]>nums[i-1] and nums[i]<=nums[i+1]:
                        continue
                    elif nums[i]>nums[i-1]:
                        arr[i]=nums[i]+1
                    elif nums[i]<=nums[i+1]:
                        arr[i]=nums[i]-1
            k-=1
            nums=arr
        return nums