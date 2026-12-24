class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_str = []
        for char in s:
            if char.isalnum():
                cleaned_str.append(char.lower())
        
        return cleaned_str == cleaned_str[::-1]