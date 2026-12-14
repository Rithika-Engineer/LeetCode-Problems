class Solution(object):
    def isPalindrome(self, s):
        original = ""
        for a in s:
            if a.isalnum():
                original += a.lower()

        rev = ""
        for a in original:
            rev = a + rev
        if original == rev:
            return True
        else:
            return False