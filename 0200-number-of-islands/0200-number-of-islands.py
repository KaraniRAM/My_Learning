class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        r=len(grid)
        c=len(grid[0])
        count=0
        vis=[[0]*c for i in range(r)]
        from collections import deque
        que=deque()
        def bfs(ro,co):
            vis[ro][co]=1
            que.append([ro,co])
            while que:
                row,col=que.popleft()
                di=[(0,1),(1,0),(-1,0),(0,-1)]
                for i,j in di:
                    nr,nc=row+i,col+j
                    if 0<=nr<r and 0<=nc<c and vis[nr][nc]==0 and grid[nr][nc]=="1":
                        que.append([nr,nc])
                        vis[nr][nc]=1


        for i in range(r):
            for j in range(c):
                if vis[i][j]==0 and grid[i][j]=="1":
                    bfs(i,j)
                    count+=1
        return count