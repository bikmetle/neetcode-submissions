class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = dict()
        max_length = 0
        for index, char in enumerate(s):
            last_appear = chars.get(char, 0)
            max_length = max(max_length, index-last_appear)
            chars[char] = index

        return max_length
