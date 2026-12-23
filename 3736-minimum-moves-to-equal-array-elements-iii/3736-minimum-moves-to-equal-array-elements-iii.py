class Solution:
    def minMoves(self, nums: List[int]) -> int:
        m = max(nums)
        count = 0
        for n in nums:
            count += m-n
        return count