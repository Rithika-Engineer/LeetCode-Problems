class Solution(object):
    def removeDuplicates(self, nums):
        result=[]
        for i in nums:
            if i not in result:
                result.append(i)
        nums[:] = result
        return len(result)


        