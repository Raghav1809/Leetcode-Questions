class Solution(object):
    def subsetXORSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def solve(index, curr_xor):
            if index == len(nums):
                return curr_xor
            
            include = solve(index+1, curr_xor ^ nums[index])

            exclude = solve(index+1, curr_xor)

            return include + exclude
        
        return solve(0,0)