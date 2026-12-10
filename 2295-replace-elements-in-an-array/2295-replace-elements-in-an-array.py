class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i,v in enumerate(nums):
            d[v]=i

        for i,j in operations:

            if i in d:
                idx=d.pop(i)
                d[j]=idx
        for k,v in d.items():
            nums[v]=k
        return (nums)