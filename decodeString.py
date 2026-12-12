"""
Parses each char in string. Starts with a call to decode(). When a number is
encountered it's pushed onto stack and then a recursive call to decode is made.
Should be O(kn)
"""

from Tester import Tester


class Solution:

    def __init__(self) -> None:
        self.chars = []  # Chars to be combined to make final string
        self.stack = []

    def push_number(self, s: str, i: int) -> int:
        """Push number to stack where number is substr in string

        Args:
            s (str): input string
            i (int): index in string where number starts

        Returns:
            int: number of input characters consumed (number of digits)
        """
        num_start, num_end = i, i + 1
        while s[num_end].isdigit():
            num_end += 1
        num = s[num_start:num_end]
        self.stack.append(int(num))
        return len(num)

    def decode(self, s: str, offset: int) -> int:
        """Push alpha chars to chars array

        Args:
            s (str): input string to get chars from
            offset (int): starting position in s

        Returns:
            int: number of input characters consumed
        """
        repeat = self.stack.pop()  # Number of times to push substr
        start = len(self.chars)  # Where this section's output begins
        i = offset  # To track how many chars consumed

        while i < len(s):
            if s[i] == "[":
                i += 1
            elif s[i].isdigit():
                i += self.push_number(s, i)  # Number of chars consumed
                i += self.decode(s, i)
            elif s[i].isalpha():
                self.chars.append(s[i])
                i += 1
            elif s[i] == "]":
                i += 1
                break

        # Duplicate decoded substring and return chars consumed
        self.chars[start:] *= repeat
        return i - offset

    def decodeString(self, s: str) -> str:
        self.stack.append(1)
        self.decode(s, 0)
        return "".join(self.chars)


if __name__ == "__main__":
    t = Tester()

    s = "3[a]2[bc]"
    t.test_expected("aaabcbc", Solution().decodeString(s))

    s = "3[a2[c]]"
    t.test_expected("accaccacc", Solution().decodeString(s))

    s = "2[abc]3[cd]ef"
    t.test_expected("abcabccdcdcdef", Solution().decodeString(s))
