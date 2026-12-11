class Solution:
    def alternatingSum(self, a: List[int]) -> int:
        e,o=0,0 
        for i in range(len(a)):
            if i%2==0:
                e+=a[i]
            else:
                o+=a[i]
        return e-o
