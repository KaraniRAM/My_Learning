class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        l=[]
        def find(x,s):     
            if x==len(nums):
                l.append(s)
                return    
            find(x+1,s+[nums[x]])          
            find(x+1,s)
        find(0,[])
        return l
        