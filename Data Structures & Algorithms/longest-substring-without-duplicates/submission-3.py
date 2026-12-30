class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1

        seen = set()

        left, right = 0, 0

        count = 0
        # newCount = 0

        for char in s:
            if char not in seen:
                seen.add(char)
            else:
                while char in seen:
                        seen.discard(s[left])
                        left += 1
                seen.add(char)   

            right += 1

            window = right - left
            count = max(count, window)

        return count
