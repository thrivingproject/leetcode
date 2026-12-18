from Tester import Tester


class Solution:

    def count_consecutive(self, s: str, i: int) -> int:
        """Count consecutive ()

        Args:
            s (str): input string
            i (int): starting index in input string

        Returns:
            int: number of chars in input string that consecutive () consume
        """
        chars = 0  # Length of consecutive ()

        while i + chars < len(s):
            if chars % 2 == 0:
                if s[i + chars] == ")":
                    break
                else:
                    chars += 1
            else:  # chars % 2 == 0
                if s[i + chars] == "(":
                    break
                else:
                    chars += 1

        return chars if chars % 2 == 0 else chars - 1

    def expand_right(self, s: str, right: int):
        """Expand right past consecutive "()" substrings

        Args:
            s (str): _description_
            right (int): _description_

        Returns:
            _type_: _description_
        """
        left = right  # Copy of right to see how many chars right moves

        while right < len(s) - 1:
            if s[right] == "(" and s[right + 1] == ")":
                right += 2
            else:
                break

        return right - left  # How many chars right moved

    def expand(self, s: str, left: int, right: int) -> tuple[int, int]:
        while left > 0 and right < len(s) - 1:
            if s[left - 1] == "(" and s[right + 1] == ")":
                left -= 1
                right += 1
            else:
                expanded = self.expand_right(s, right + 1)
                if expanded == 0:
                    break
                right += expanded

        return right - left + 1, right

    def longestValidParentheses(self, s: str) -> int:
        """Get a (), expand left and right if left is ( and right is ), expand right if ()

        Args:
            s (str): _description_

        Returns:
            int: _description_
        """
        i = 0
        last_end = 0
        best = 0
        last = 0
        while i < len(s):
            cur = 0
            expanded = self.expand_right(s, i)
            if expanded == 0:
                i += 1
            else:
                cur, right = self.expand(s, i, i + expanded - 1)
                if right - cur == last_end:
                    # This substring started where last substring ended
                    cur += last

                last_end = right  # Where last substr ended
                last = cur  # Length of last substring
                best = max(cur, best)
                i = right + 1

        return best

    # def longestValidParentheses(self, s: str) -> int:
    #     """Get length of longest valid parens substring

    #     Args:
    #         s (str): input string

    #     Returns:
    #         int: length
    #     """
    #     lefts = 0  # Left parens unclosed
    #     i = 0  # Current position in input string
    #     best = last = current = 0  # Valid parens substring
    #     ndx_last = 0  # Where last substring started

    #     while i < len(s):
    #         if s[i] == "(":
    #             # Count consecutive ()
    #             if count := self.count_consecutive(s, i):
    #                 current += count
    #                 i += count
    #                 # Count how many () the consecutive () are wrapped in
    #                 while i < len(s) and s[i] == ")" and lefts:
    #                     lefts -= 1
    #                     i += 1
    #                     current += 2

    #                 # This is the end of this (()..()) sequence
    #                 if i - current - last == ndx_last:
    #                     # It's a continuation
    #                     current += last
    #                 best = max(best, current)

    #                 # Reset
    #                 ndx_last = i - current
    #                 last = current
    #                 current = 0
    #             else:
    #                 lefts += 1
    #                 i += 1
    #         else:
    #             i += 1

    #     return best


if __name__ == "__main__":
    test = Tester()
    sol = Solution()
    # Best is either longest consecutive ()..()
    # Or ()..() wrapped in ()
    # Or combination of above
    # So find all of them and mark their locations
    # At the end return longest, including ones that are back to back
    test.expect(22, sol.longestValidParentheses(")(((((()())()()))()(()))("))
    test.expect(2, sol.longestValidParentheses("(()"))  # b=0, c=2, l=1
    test.expect(4, sol.longestValidParentheses("(())"))  # b=c=4, l=0
    test.expect(4, sol.longestValidParentheses("()()"))  # b=0, c=4, l=0
    test.expect(2, sol.longestValidParentheses("()(()"))  # b=0, c=4, l=1
    test.expect(4, sol.longestValidParentheses("(()()"))
    test.expect(4, sol.longestValidParentheses("()()("))
    test.expect(2, sol.longestValidParentheses("()(()(()"))
    test.expect(6, sol.longestValidParentheses("()(())"))
    test.expect(4, sol.longestValidParentheses(")()())"))
    test.expect(0, sol.longestValidParentheses(""))
