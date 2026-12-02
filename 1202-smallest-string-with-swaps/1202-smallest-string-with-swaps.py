
class Solution(object):
    def smallestStringWithSwaps(self,s,pairs):
        from collections import defaultdict
        parent=list(range(len(s)))
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            pa=find(a)
            pb=find(b)
            if pa!=pb:
                parent[pa]=pb
        for a,b in pairs:
            union(a,b)
        groups=defaultdict(list)
        for i in range(len(s)):
            root=find(i)
            groups[root].append(s[i])
        for root in groups:
            groups[root].sort(reverse=True)
        result=[]
        for i in range(len(s)):
            root=find(i)
            result.append(groups[root].pop())
        return "".join(result)
