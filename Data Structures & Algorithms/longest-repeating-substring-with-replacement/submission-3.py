class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right, maxFreq, result = 0, 0, 0, 0

        freq = {}

        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1
            maxFreq = max(maxFreq, freq[s[right]])

            replacements = (right - left + 1) - maxFreq

            if replacements > k:
                
                freq[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)
            right += 1
            

        return result       