class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        alphabet="abcdefghijklmnopqrstuvwxyz"
        ans=""
        for i in range(len(s)):
            if s[i].isdigit():
                a=alphabet.index(s[i-1])+int(s[i])
                ans+=alphabet[a]
            else:
                ans+=s[i]
        return ans