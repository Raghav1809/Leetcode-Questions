class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        mx = 0
        lst = []
        
        for char in s:
            if char in lst:
                lst = lst[lst.index(char) + 1:]
            
            lst.append(char)
            mx = max(mx, len(lst))
            
        return mx