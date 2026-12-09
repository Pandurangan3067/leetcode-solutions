class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        a="abcdefghijklmnopqrstuvwxyz"
        r=""
        for w in words:
            s=0
            for c in w:
                s+=weights[a.index(c)]
            r+=a[(s%26+1)*-1]
        return r
