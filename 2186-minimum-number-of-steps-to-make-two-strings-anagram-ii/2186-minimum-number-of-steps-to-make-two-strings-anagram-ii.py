class Solution(object):
    def minSteps(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        from collections import Counter
        cs=Counter(s)
        ct=Counter(t)
        ans=0
        for i in cs:
            ans+=abs(cs[i]-ct[i])
        for i in ct:
            if i not in cs:
                ans+=ct[i]
        return ans