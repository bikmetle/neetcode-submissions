class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+", "-", "*", "/"}
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                operand_2, operand_1 = stack.pop(), stack.pop()
                if token == "+":
                    total = operand_1 + operand_2
                elif token == "-":
                    total = operand_1 - operand_2
                elif token == "*":
                    total = operand_1 * operand_2
                else:
                    total = abs(operand_1) // abs(operand_2)
                    if (operand_1 < 0) != (operand_2 < 0):
                        total = -total
                stack.append(total)

        return stack[0]
