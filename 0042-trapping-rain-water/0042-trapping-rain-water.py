class Solution:
    def trap(self, height: list[int]) -> int:
        i=0
        j=len(height)-1
        water=0
        left_max=right_max=0
        while i<=j:
            if height[i]<=height[j]:
                left_max=max(left_max,height[i])
                if height[i]<left_max:
                    water+=left_max-height[i]
                
                i+=1
            else:
                right_max=max(right_max,height[j])
                if height[j]<right_max:
                    water+=right_max-height[j]
                j-=1
        return water
