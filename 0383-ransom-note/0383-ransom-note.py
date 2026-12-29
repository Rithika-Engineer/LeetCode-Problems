class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        for a in ransomNote:
            if a not in magazine:
                return False
            magazine = magazine.replace(a, "", 1)

        return True