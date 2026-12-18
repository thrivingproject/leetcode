from Tester import Tester


class Solution:
    def isValid(self, s: str) -> bool:
        """Push open brackets, match closing brackets to top of stack"""

        opens = []  # Holds open brackets ({[

        for bracket in s:
            match bracket:
                case "(" | "{" | "[":
                    # Push opening brackets
                    opens.append(bracket)
                case _:
                    if not opens:
                        # Nothing on top of stack to pop
                        return False
                    # Make sure top of stack matching bracket
                    match opens.pop():
                        case "(":
                            if bracket != ")":
                                return False
                        case "[":
                            if bracket != "]":
                                return False
                        case "{":
                            if bracket != "}":
                                return False

        return len(opens) == 0


if __name__ == "__main__":
    t = Tester()
    t.expect(True, Solution().isValid("()"))
