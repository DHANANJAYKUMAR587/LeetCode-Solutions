class Solution(object):
    def countPoints(self, rings):
        """
        :type rings: str
        :rtype: int
        """
        zero=[]
        one=[]
        two=[]
        three=[]
        four=[]
        five=[]
        six=[]
        seven=[]
        eight=[]
        nine=[]
        for i in range(0,len(rings),2):
            a=rings[i:i+2]
            if int(a[1])==0:
                zero.append(a[0])
            elif int(a[1])==1:
                one.append(a[0])
            elif int(a[1])==2:
                two.append(a[0])
            elif int(a[1])==3:
                three.append(a[0])
            elif int(a[1])==4:
                four.append(a[0])
            elif int(a[1])==5:
                five.append(a[0])
            elif int(a[1])==6:
                six.append(a[0])
            elif int(a[1])==7:
                seven.append(a[0])
            elif int(a[1])==8:
                eight.append(a[0])
            elif int(a[1])==9:
                nine.append(a[0])
        result=[]
        result.append(zero)
        result.append(one)
        result.append(two)
        result.append(three)
        result.append(four)
        result.append(five)
        result.append(six)
        result.append(seven)
        result.append(eight)
        result.append(nine)
        c=0
        for i in result:
            if len(set(i))==3:
                c+=1
        return c
