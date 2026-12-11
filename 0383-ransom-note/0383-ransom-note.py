class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        ransomNote = sorted(ransomNote)
        magazine = sorted(magazine)

        if len(ransomNote) <= len(magazine):
            for char in ransomNote:
                if char in magazine:
                    magazine.remove(char)
                else:
                    return False
            return True
        else:
            return False