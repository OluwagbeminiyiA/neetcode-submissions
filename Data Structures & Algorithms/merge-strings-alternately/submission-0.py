class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        min_ = min(len(word1), len(word2))
        res = ""
        start = 0
        

        while start < min_:
            res += word1[start] + word2[start]
            start += 1

        if start < len(word1):
            res += word1[start:]

        if start < len(word2):
            res += word2[start:]

        return res 