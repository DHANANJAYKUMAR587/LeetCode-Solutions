class Solution(object):
    def findWinners(self, matches):
        """
        :type matches: List[List[int]]
        :rtype: List[List[int]]
        """
        ans=[]
        for i in matches:
            ans.append(i[1])
        one=[]
        for i in matches:
            one.append(i[1])
        result=[]
        d={}
        for i in one:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for key,val in d.items():
            if val==1:
                result.append(key)
        win=[]
        for i in matches:
            win.append(i[0])
        loss=[]
        for i in matches:
            loss.append(i[1])
        result1=[]
        loss=set(loss)
        for i in win:
            if i not in loss:
                result1.append(i)
        return sorted(list(set(result1))),sorted(list(set(result)))