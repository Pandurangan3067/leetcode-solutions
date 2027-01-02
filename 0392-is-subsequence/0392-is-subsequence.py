class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n=len(s)
        if len(s)==0:
            return True
        a=0
        for i in t:
            if a==n:
                return True
            if s[a]==i:
                print(a,s[a],i)
                a+=1
                
        if a==n:
            return True 
        else:
            return False       