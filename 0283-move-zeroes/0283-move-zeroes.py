class Solution:
    def moveZeroes(self, a: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(a)
        s=0
        for i in range(n):
            if a[i]!=0:
                a[s]=a[i]
                s+=1
                
        for i in range(s,n):
            a[i]=0
        
