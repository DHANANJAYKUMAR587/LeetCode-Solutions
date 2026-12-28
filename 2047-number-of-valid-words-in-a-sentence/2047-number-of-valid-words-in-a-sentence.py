class Solution(object):
    def countValidWords(self, sentence):
        """
        :type sentence: str
        :rtype: int
        """
        alpha="abcdefghijklmnopqrstuvwxyz"
        pun="!.,"
        c=0
        s=sentence.split(" ")
        for i in s:
            if len(i)==0:
                continue
            a=0
            p=0
            for j in i:
                if j in alpha:
                    a+=1
                elif j in pun:
                    p+=1
            if len(i)==a:
                c+=1
            elif "-" in i:
                h=i.index("-")
                if (i.count("-")==1 and h>0 and h<len(i)-1 and i[h-1] in alpha and i[h+1] in alpha and a+p+1==len(i) and (p==0 or (p==1 and i[-1] in pun))):
                    c+=1
            elif p>0:
                if p==1 and i[-1] in pun and a+p==len(i):
                    c+=1
        return c