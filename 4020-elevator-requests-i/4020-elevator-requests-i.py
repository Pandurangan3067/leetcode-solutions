class Solution:
    def elevatorRequests(self, n: int, a: list[int]) -> int:
        s,c=0,0
        for i in range(len(a)):
            if c==a[i]:
                continue
            s+=abs(c-a[i])
            c=a[i]
        return s