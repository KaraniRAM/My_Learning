class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        def solve(grid):
            dp=[[0]*m for _ in range(n)]
            total=0
            for i in range(n):
                for j in range(m):
                    if grid[i][j]==1:
                        dp[i][j]=1
            for i in range(n-2,-1,-1):
                for j in range(1,m-1):
                    if dp[i][j]!=0:
                        dp[i][j]=1+min(dp[i+1][j-1],dp[i+1][j+1],dp[i+1][j])
                        total+=dp[i][j]-1
            return total
        return solve(grid)+solve(grid[::-1])