class Solution(object):
    def minFallingPathSum(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: int
        """
        dp=[[float('inf')]* (len(matrix)+2) for i in range(len(matrix))]
        for i in range(1,len(matrix)+1):
            dp[0][i]=matrix[0][i-1]
        for i in range(1,len(matrix)):
            for j in range(1,len(matrix)+1):
                dp[i][j]=matrix[i][j-1]+min(dp[i-1][j],dp[i-1][j+1],dp[i-1][j-1])
        mi=float('inf')
        for i in range(1,len(matrix)+1):
            mi=min(mi,dp[len(matrix)-1][i])
        return mi

        