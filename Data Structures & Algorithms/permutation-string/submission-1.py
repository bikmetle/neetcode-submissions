class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        right = left + len(s1)
        s1_counter = Counter(s1)
        while right <= len(s2):
            if Counter(s2[left:right]) == s1_counter:
                return True
            left+=1
            right+=1

        return False
