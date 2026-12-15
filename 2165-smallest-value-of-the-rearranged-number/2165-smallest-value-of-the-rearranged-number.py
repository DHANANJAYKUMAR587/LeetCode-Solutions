class Solution(object):
    def smallestNumber(self, num):
        """
        :type num: int
        :rtype: int
        """
        a=list(sorted(str(abs(num))))
        if num>0:
            if a[0]=="0":
                for i in range(len(a)):
                    if a[i]!="0":
                        a[0],a[i]=a[i],a[0]
                        break
            return int("".join(a))
        elif num<0:
            a.sort(reverse=True)
            return -int("".join(a))
        else:
            return 0