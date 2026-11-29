class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        g={key:[] for key in range(n)}
        for i,j in edges:
            g[i].append(j)
            g[j].append(i)
        from collections import deque
        que=deque()
        vis=set()
      
        def bfs(st):
        
            que.append(st)
            vis.add(st)
            while que:
                node=que.popleft()
                if node==destination:
                    return True
                for neig in g[node]:
                    if neig  not in vis:
                        que.append(neig)
                        vis.add(neig)
            return False
        ans=bfs(source)
        return ans