class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        output = ''
        for i in words:
            weight = 0
            for char in i:
                weight += weights[ord(char) - 97]
            output += chr(122 - weight%26)
        return output