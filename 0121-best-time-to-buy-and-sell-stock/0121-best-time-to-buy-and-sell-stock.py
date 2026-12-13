class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minpr = float("inf")
        max_profit = 0

        for price in prices:
            if price < minpr:
                minpr = price
            elif price - minpr > max_profit:
                max_profit = price - minpr
        
        return max_profit
        
