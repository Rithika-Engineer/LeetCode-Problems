class Solution(object):
    def removeElement(self, nums, val):
        count = 0
        result = []

        for i in range(len(nums)):
            if nums[i] != val:
                result.append(nums[i])
                count += 1
        for i in range(count):
            nums[i] = result[i]

        return count