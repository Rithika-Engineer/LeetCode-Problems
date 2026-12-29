class Solution(object):
    def twoSum(self, nums, target):
      data={}
      for i in range(len(nums)):
        current=nums[i]
        required=target-current
        if required in data:
            return [data[required], i]
        data[current] = i
      