class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n=len(land)
        m=len(land[0])
        directions=[(0,1),(1,0)]
        ans=[]
        visited=set([])
        for i in range(n):
            for j in range(m):
                if land[i][j]==1 and (i,j) not in visited:
                    queue=deque([(i,j)])
                    res=[i,j]
                    visited.add((i,j))
                    end_x=i
                    end_y=j
                    while queue:
                        x,y=queue.popleft()
                        end_x=x
                        end_y=y
                        for a,b in directions:
                            nx=x+a
                            ny=y+b
                            if 0<=nx<n and 0<=ny<m and (nx,ny) not in visited and land[nx][ny]==1:
                                queue.append((nx,ny))
                                visited.add((nx,ny))
                    res.append(end_x)
                    res.append(end_y)
                    ans.append(res)
        return ans
                


