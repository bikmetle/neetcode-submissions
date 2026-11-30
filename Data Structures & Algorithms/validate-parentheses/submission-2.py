class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False

        closing_dict = {"]": "[", "}": "{", ")": "("}

        stack = []
        for char in s:
            if char not in closing_dict:
                stack.append(char)
                continue

            if stack == []:
                return False

            if stack[-1] != closing_dict[char]:
                return False

            stack.pop()

        return stack == []
