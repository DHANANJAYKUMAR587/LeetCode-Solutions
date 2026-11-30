class Solution(object):
    def removeAnagrams(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        ans=[]
        for i in words:
            if not ans or sorted(ans[-1]) != sorted(i):
                ans.append(i)
        return ans