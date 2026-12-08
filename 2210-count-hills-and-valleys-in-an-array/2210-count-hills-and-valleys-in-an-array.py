class Solution(object):
    def countHillValley(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        arr = []
        for i in nums:
            if not arr or arr[-1] != i:
                arr.append(i)
        for i in range(len(arr)):
            if i==0:
                continue
            elif i==len(arr)-1:
                continue
            elif arr[i]>arr[i+1] and arr[i]<arr[i-1]:
                continue
            elif arr[i]<arr[i+1] and arr[i]>arr[i-1]:
                continue
            elif arr[i]<arr[i+1] and arr[i]<arr[i-1]:
                count+=1
            elif arr[i]>arr[i+1] and arr[i]>arr[i-1]:
                count+=1
        return count