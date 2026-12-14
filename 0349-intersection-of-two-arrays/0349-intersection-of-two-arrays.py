class Solution(object):
    def intersection(self, nums1, nums2):
        result=[]
        for i in nums1:
            for j in nums2:
                if i==j:
                    if i not in result:
                        result.append(i)
        return result
        