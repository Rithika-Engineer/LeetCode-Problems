class Solution(object):
    def isPalindrome(self, x):
       s=str(x)
       rev=""
       for i in s:
        rev=i+rev
       if s==rev:
            return True
       else:
            return False