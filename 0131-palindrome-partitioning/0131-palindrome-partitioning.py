class Solution(object):
    def partition(self, s):
        """
        :type s: str
        :rtype: List[List[str]]
        """
        part=[]
        def find(index,li):
            if index==len(s):
                part.append(li[:])
                return 
            for i in range(index,len(s)):
                sub=s[index:i+1]
                li.append(sub)
                find(i+1,li)
                li.pop()
        find(0,[])
        parti=[]
        for i in part:
            c=0
            for j in i:
                if j==j[::-1]:
                    c+=1
            if c==len(i):
                parti.append(i)
        return(parti)
        return part