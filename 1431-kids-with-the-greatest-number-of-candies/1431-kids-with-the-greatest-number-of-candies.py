class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        ans = []

        # candies = sorted(candies)

        candmax = max(candies)

        for val in candies:
            if val + extraCandies >= candmax:
                ans.append(True)
            else:
                ans.append(False)

        return ans
