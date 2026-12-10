class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans = []

        def solve(index, current):
            if index == len(nums):
                ans.append(current[:])
                return
            
            current.append(nums[index])
            solve(index+1, current)

            current.pop()
            solve(index+1, current)
        
        solve(0,[])
        return ans