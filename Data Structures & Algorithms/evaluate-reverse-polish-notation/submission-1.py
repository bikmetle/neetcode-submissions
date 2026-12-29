class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ["+", "-", "*", "/"]
        for token in tokens:
            if token in operands:
                total = eval(f"{stack[-2]}{token}{stack[-1]}")
                stack = stack[:-2]
                stack.append(total)
            else:
                stack.append(token)

        return int(stack[0])
