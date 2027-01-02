class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        l=[]
        res=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        for  key,value in d.items():
            if value>len(nums)//3:
                l.append(key)
        return l