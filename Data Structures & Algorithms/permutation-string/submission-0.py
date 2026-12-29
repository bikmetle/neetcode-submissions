class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        right = left + len(s1)
        while right <= len(s2):
            is_found = True
            for s in s1:
                if s not in s2[left:right]:
                    is_found = False

            if not is_found:
                left+=1
                right+=1

            else:
                return True

        return False
