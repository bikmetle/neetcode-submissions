class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = dict()
        left = 0
        max_len = 0
        result = 0
        for right in range(len(s)):
            chars[s[right]] = chars.get(s[right], 0) + 1
            max_len = max(max_len, chars[s[right]])

            if (right-left+1) - max_len > k:
                chars[s[left]] -= 1
                left += 1

            result = max(result, (right-left+1))
        return result
