class Solution:
    def minMoves(self, a: List[int]) -> int:
        m,s=max(a),0
        for i in a:
            s+=(m-i)
        return s
