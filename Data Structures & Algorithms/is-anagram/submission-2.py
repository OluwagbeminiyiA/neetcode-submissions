class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        char_count = {}
        t_count = {}

        for char in s:
            char_count[char] = char_count.get(char, 0) + 1

        
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1

        return char_count == t_count