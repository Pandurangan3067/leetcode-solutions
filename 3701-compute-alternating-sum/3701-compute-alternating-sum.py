class Solution:
    def alternatingSum(self, a: List[int]) -> int:
        s=0 
        for i in range(len(a)):
            if i%2==0:
                s+=a[i]
            else:
                s-=a[i]
        return s
