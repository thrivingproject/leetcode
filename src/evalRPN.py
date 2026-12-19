class Solution:
    def _solve(self, operator: str, op1: int, op2: int):
        match operator:
            case "+":
                return op1 + op2
            case "-":
                return op2 - op1
            case "*":
                return op1 * op2
            case "/":
                return int(op2 / op1)
            case _:
                raise ValueError(f"Bad operator {operator}")

    def evalRPN(self, tokens: list[str]) -> int:
        operands = []  # Numbers to apply operator to

        for t in tokens:
            match t:
                case "-" | "+" | "/" | "*":
                    operands.append(self._solve(t, operands.pop(), operands.pop()))
                case _:
                    operands.append(int(t))

        return operands.pop()


if __name__ == "__main__":
    tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
    out = Solution().evalRPN(tokens)
    print(out)
