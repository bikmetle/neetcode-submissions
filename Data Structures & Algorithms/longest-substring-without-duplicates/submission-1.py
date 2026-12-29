class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        len_s = len(s)
        chars = dict()
        max_length = 0
        for index, char in enumerate(s):
            last_appear = chars.get(char, len_s)
            max_lenth = (max_length, last_appear-index)
            chars[char] = index

        return max_length
