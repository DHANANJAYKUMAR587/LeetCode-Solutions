class Solution(object):
    def divideString(self, s, k, fill):
        """
        :type s: str
        :type k: int
        :type fill: str
        :rtype: List[str]
        """
        ans=[]
        for i in range(0,len(s),k):
            N=s[i:i+k]
            a=""
            for j in range(len(N)):
                a+=N[j]
            if len(a)!=k:
                b=k-len(a)
                while b!=0:
                    a+=fill
                    b-=1
                ans.append(a)
            else:
                ans.append(a)
        return ans