class Solution:
    def checkPrimeFrequency(self, a: List[int]) -> bool:
        d=dict()
        for i in a:
            if i not in d:
                d[i]=1
            else:
                d[i]=d[i]+1
        for i in d.values():
            if i in {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97}:
                return True
        return False