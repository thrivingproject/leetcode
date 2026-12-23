class Solution:
    def get_num(self, s: str, start: int) -> tuple[int, int]:
        """Get a digit from a string

        Args:
            s (str): string number is contained in
            start (int): index where number starts

        Returns:
            tuple[int, int]: (number, number of digits)
        """
        end = start
        end += 1
        while end < len(s) and (s[end].isdigit() or s[end].isspace()):
            end += 1
        return (int(s[start:end]), end - start)

    def calculate(self, s: str) -> int:
        """Plus and minus operators only"""
        operands: list[int] = []
        """Numbers"""
        sign = 1
        """Of next number"""

        i = 0
        while i < len(s):
            add = 1
            """Ammount to increment at end of loop"""
            if s[i] == "-":
                sign = -1
            elif s[i].isdigit():
                number, digits = self.get_num(s, i)
                operands.append(sign * number)
                # Reset sign since it's negative for only one use
                sign = 1
                # Don't add anything at end of loop since we moved past already
                add = digits
            elif s[i] == "*":
                number, digits = self.get_num(s, i + 1)
                operands.append(operands.pop() * number)
                add = 1 + digits
            elif s[i] == "/":
                number, digits = self.get_num(s, i + 1)
                operands.append(int(operands.pop() / number))
                add = 1 + digits
            i += add

        return sum(operands)


if __name__ == "__main__":
    # 2 - 0 + 30 - 56 + 0
    # 32 - 56
    # -24
    print(Solution().calculate("1*2-3/4+5*6-7*8+9/10"))  # 24
    print(Solution().calculate("0-2147483647"))  # -2147483647
    print(Solution().calculate(s="3+2*2"))  # 7
    print(Solution().calculate(" 3/2 "))  # 1
    print(Solution().calculate(s=" 3+5 / 2 "))  # 5
    print(Solution().calculate("1+1+1"))  # 3
    print(Solution().calculate("1-1+1"))  # 1
