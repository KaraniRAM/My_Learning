class Solution(object):
    def sortItems(self,n,m,group,beforeItems):
        from collections import deque
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        item_graph=[[] for i in range(n)]
        group_graph=[[] for i in range(m)]
        item_indegree=[0]*n
        group_indegree=[0]*m
        for i in range(n):
            for j in beforeItems[i]:
                item_graph[j].append(i)
                item_indegree[i]+=1
                if group[j]!=group[i]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]]+=1
        def topoSort(graph,indegree):
            q=deque()
            for i in range(len(indegree)):
                if indegree[i]==0:
                    q.append(i)
            result=[]
            while q:
                node=q.popleft()
                result.append(node)
                for nei in graph[node]:
                    indegree[nei]-=1
                    if indegree[nei]==0:
                        q.append(nei)
            if len(result)==len(indegree):
                return result
            return []
        sorted_groups=topoSort(group_graph,group_indegree)
        if not sorted_groups:
            return []
        sorted_items=topoSort(item_graph,item_indegree)
        if not sorted_items:
            return []
        group_items=[[] for i in range(m)]
        for item in sorted_items:
            group_items[group[item]].append(item)
        answer=[]
        for g in sorted_groups:
            answer.extend(group_items[g])
        return answer