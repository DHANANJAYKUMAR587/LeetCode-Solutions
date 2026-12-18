class Solution(object):
    def checkValid(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: bool
        """
        for i in range(len(matrix)):
            a=sorted(set(matrix[i]))
            if len(matrix[i])!=len(a):
                return False
            if i<len(matrix)-1:
                b=sorted(set(matrix[i+1]))
                if a!=b:
                    return False
        n=len(matrix)
        for i in range(n):
            col=[matrix[j][i] for j in range(n)]
            if len(col)!=len(set(col)):
                return False
        return True