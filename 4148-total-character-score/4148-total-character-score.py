class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        d={}
        for i in word:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        result=0
        for i in range(len(chars)):
            if chars[i] in d:
                result+=min(d[chars[i]],limits[i])
        return result