class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        stack = []
        for char in s:
            if char in ["(", "{", "["]:
                stack.append(char)
                continue
            last_char = stack.pop() if stack else None
            if char == "]" and last_char != "[":
                return False
            if char == ")" and last_char != "(":
                return False
            if char == "}" and last_char != "{":
                return False

        return stack == []
