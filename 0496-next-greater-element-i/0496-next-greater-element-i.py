class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        l=[]
        for i in nums1:
            f=False
            j=nums2.index(i)
            for k in range(j,len(nums2)):
                if nums2[k]>i:
                    f=True
                    l.append(nums2[k])
                    break
            if not f:
                l.append(-1)
        return l