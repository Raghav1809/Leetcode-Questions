class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        answer = []

        def solve(start, current):
            if len(current) == k:
                answer.append(current[:])
                return

            for i in range(start, n + 1):
                current.append(i)
                solve(i + 1, current)
                current.pop()

        solve(1, [])
        return answer