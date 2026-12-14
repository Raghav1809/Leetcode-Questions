class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """
        dic = dict(zip(heights, names))
        
        sort_height = sorted(dic.items(), key=lambda item: item[0], reverse=True)
        
        return [item[1] for item in sort_height]