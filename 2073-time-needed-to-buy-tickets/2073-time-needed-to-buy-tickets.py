class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        target = tickets[k]
        total_time = 0

        for i, count in enumerate(tickets):
            if i <= k:
                total_time += min(count, target)
            else:
                total_time += min(count, target - 1)

        return total_time






       