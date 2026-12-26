class Solution(object):
    def countVowelSubstrings(self, word):
        """
        :type word: str
        :rtype: int
        """
        vowels=["a","e","i","o","u"]
        c=0
        for i in range(len(word)):
            for j in range(i+1,len(word)+1):
                a=word[i:j]
                if sorted(list(set(a)))==vowels:
                    c+=1
        return c