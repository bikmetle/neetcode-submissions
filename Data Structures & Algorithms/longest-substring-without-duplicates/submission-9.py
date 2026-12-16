class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique_s = set()
        left = 0
        max_length = 0

        for char in s:
            while char in unique_s:
                unique_s.remove(s[left])
                left+=1
            unique_s.add(char)
            max_length = max(max_length, len(unique_s))

        return max_length
