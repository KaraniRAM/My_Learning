class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi=curr=nums[0]
        for i in range(1,len(nums)):
            curr=max(curr+nums[i],nums[i])
            maxi=max(maxi,curr)
        return maxi
