class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        len_s = len(s)
        chars = dict()
        max_length = len_s
        for index, char in enumerate(s):
            last_appear = chars.get(char, len_s)
            max_length = max(max_length, index-last_appear)
            chars[char] = index

        return max_length
