class Solution:
    def smallestIndex(self, a: List[int]) -> int:
        for i in range(len(a)):
            s=0
            n=a[i]
            while n>0:
                s+=n%10
                n//=10
            if s==i:
                return i
        return -1
