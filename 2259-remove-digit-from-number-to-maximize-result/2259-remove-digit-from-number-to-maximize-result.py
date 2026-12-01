class Solution(object):
    def removeDigit(self, number, digit):
        """
        :type number: str
        :type digit: str
        :rtype: str
        """
        ans=[]
        number=list(number)
        for i in range(len(number)):
            if number[i]==digit:
                temp=number[:i]+number[i+1:]
                ans.append("".join(temp))
        return max(ans)