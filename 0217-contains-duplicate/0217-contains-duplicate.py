class Solution(object):
    def containsDuplicate(self, nums):
      result=set()
      for i in nums:
          if i in result:
                return True
          else:
                 result.add(i)
      return False



        