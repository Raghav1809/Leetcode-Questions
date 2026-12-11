class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0)+1
        

        ans = []

        for num in freq:
            if freq[num] == 1:
                ans.append(num)
            
        
        result = sum(ans)

        return result
