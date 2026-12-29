class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]
        for token in tokens:
            if token in operators:
                operand_2, operand_1 = int(stack.pop()), int(stack.pop())
                total = eval(f"{operand_1}{token}{operand_2}")
                stack.append(total)
            else:
                stack.append(token)

        return int(stack[0])
