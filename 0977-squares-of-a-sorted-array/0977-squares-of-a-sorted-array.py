class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        r=[]
        for n in nums:
            r+=[n**2]
        r.sort()
        return r

        