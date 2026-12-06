
class Solution(object):
    def validArrangement(self,pairs):
        graph={}
        indegree={}
        outdegree={}
        for start,end in pairs:
            if start not in graph:
                graph[start]=[]
            graph[start].append(end)
            outdegree[start]=outdegree.get(start,0)+1
            indegree[end]=indegree.get(end,0)+1
        start=pairs[0][0]
        for node in outdegree:
            if outdegree.get(node,0)-indegree.get(node,0)==1:
                start=node
                break
        result=[]
        def dfs(node):
            while graph.get(node):
                next_node=graph[node].pop()
                dfs(next_node)
            result.append(node)
        dfs(start)
        result.reverse()
        ans=[]
        for i in range(len(result)-1):
            ans.append([result[i],result[i+1]])
        return ans
