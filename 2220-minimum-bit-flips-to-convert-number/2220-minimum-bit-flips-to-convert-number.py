class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        c=0
        start=bin(start)[2:]
        goal=bin(goal)[2:]
        mx=max(len(start),len(goal))
        start=start.zfill(mx)
        goal=goal.zfill(mx)
        for i in range(len(start)):
            if start[i]!=goal[i]:
                c+=1
        return c