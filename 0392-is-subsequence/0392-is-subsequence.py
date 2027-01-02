class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n_s = len(s)
        n_t = len(t)

        i = 0
        j = 0
        while i < n_s and j < n_t:
            if s[i] == t[j]:
                i += 1
            j += 1

        return i == len(s)