class Solution(object):
    def countVowels(self, word):
        """
        :type word: str
        :rtype: int
        """
        vowel="aeiou"
        c=0
        # for i in range(len(word)):
        #     for j in range(i+1,len(word)+1):
        #         a=word[i:j]
        #         for k in a:
        #             if k in vowel:
        #                 c+=1
        n=len(word)
        for i in range(n):
            if word[i] in vowel:
                c+=(i+1)*(n-i)
        return c