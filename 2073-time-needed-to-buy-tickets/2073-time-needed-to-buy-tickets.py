class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        c=0
        while len(tickets)>0:
            for i in range(len(tickets)):
                if tickets[k]==0:
                    return c
                elif tickets[i]==0:
                    continue
                else:
                    c+=1
                    tickets[i]=tickets[i]-1
        return c