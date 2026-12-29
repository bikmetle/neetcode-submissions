class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        total = None
        operand = None

        for token in tokens:
            if total is None:
                total = token
            elif operand is None:
                operand = token
            else:
                total = eval(f"{total}{token}{operand}")
                operand = None

        return int(total)
