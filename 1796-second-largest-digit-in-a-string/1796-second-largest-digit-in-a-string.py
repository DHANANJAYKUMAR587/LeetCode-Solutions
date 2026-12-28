class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        a=[]
        d="0123456789"
        for i in s:
            if i in d:
                a.append(int(i))
        a=list(sorted(set(a)))
        if len(set(a))<2:
            return -1
        else:
            return a[-2]