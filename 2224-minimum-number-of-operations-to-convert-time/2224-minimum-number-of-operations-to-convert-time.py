class Solution(object):
    def convertTime(self, current, correct):
        """
        :type current: str
        :type correct: str
        :rtype: int
        """
        hour=correct[:2]
        Min=correct[3:]
        curHour=current[:2]
        curMin=current[3:]
        remTime=(int(hour)-int(curHour))*60+int(Min)-int(curMin)
        c=0
        while remTime>0:
            if remTime>=60:
                remTime=remTime-60
                c+=1
            elif remTime>=15:
                remTime=remTime-15
                c+=1
            elif remTime>=5:
                remTime=remTime-5
                c+=1
            elif remTime>=1:
                remTime=remTime-1
                c+=1
        return c