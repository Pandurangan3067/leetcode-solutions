from collections import Counter 
class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        res = Counter(nums)
        ans = []
        for val in res.values():
            ans.append(val)
        
        for i in range(len(ans)):
            is_prime = True 
            if ans[i] < 2:
                continue 
            for j in range(2 , int(ans[i] ** 0.5) + 1):
                if ans[i] % j == 0:
                    is_prime = False 
                    break 
            if is_prime:
                return True
        return False 