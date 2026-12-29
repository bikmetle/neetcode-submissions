class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        left = 0
        min_window = ''
        t_counter = Counter(t)

        for right in range(len(t)-1, len(s)+1):
            while Counter(s[left:right]) >= t_counter:
                if not min_window or right-left < len(min_window):
                    min_window = s[left:right]
                left += 1

        return min_window
