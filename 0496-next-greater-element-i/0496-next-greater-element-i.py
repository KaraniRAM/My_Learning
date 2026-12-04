class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        l=[]
        for i in nums1:
            for j in range(len(nums2)):
                if nums2[j]==i:
                    if j!=len(nums2)-1:                      
                            k=j+1
                            f=0
                            while k<len(nums2):
                                if nums2[k]>i:
                                    l.append(nums2[k])
                                    f=1
                                    break
                                k+=1
                            if f==0:
                                l.append(-1)
                    else:
                        l.append(-1)
        return l
        