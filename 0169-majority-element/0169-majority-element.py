class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)//2
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        res=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        for key,value in d.items():
            if value > n:
                return key