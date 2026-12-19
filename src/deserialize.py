# """
# This is the interface that allows for creating nested lists.
# You should not implement it, or speculate about its implementation
# """
from Tester import Tester


class NestedInteger:
    def __init__(self, value=None):
        """
        If value is not specified, initializes an empty list.
        Otherwise initializes a single integer equal to value.
        """

    def isInteger(self):
        """
        @return True if this NestedInteger holds a single integer, rather than a nested list.
        :rtype bool
        """

    def add(self, elem):
        """
        Set this NestedInteger to hold a nested list and adds a nested integer elem to it.
        :rtype void
        """

    def setInteger(self, value):
        """
        Set this NestedInteger to hold a single integer equal to value.
        :rtype void
        """

    def getInteger(self):
        """
        @return the single integer that this NestedInteger holds, if it holds a single integer
        The result is undefined if this NestedInteger holds a nested list
        :rtype int
        """

    def getList(self):
        """
        @return the nested list that this NestedInteger holds, if it holds a nested list
        The result is undefined if this NestedInteger holds a single integer
        :rtype List[NestedInteger]
        """


class Solution:
    """
    Given a string `s` represents the serialization of a nested list, implement a
    parser to deserialize it and return the deserialized `NestedInteger`.

    Each element is either an integer or a list whose elements may also be
    integers or other lists.
    """

    def deserialize(self, s: str) -> NestedInteger:
        stack: list[NestedInteger] = []  # Holds lists

        # Guard against just string not a list
        if s[0] != "[":
            return NestedInteger(int(s))

        i = 0
        while i < len(s):
            match s[i]:
                case "[":
                    stack.append(NestedInteger())
                case ",":
                    pass
                case "]":
                    if len(stack) == 1:
                        break
                    # Add finished list to parent
                    child = stack.pop()
                    stack[-1].add(child)
                case _:
                    start = i
                    # Do i + 1 so call cases can add 1 to i at the end
                    while s[i + 1].isdigit():
                        i += 1
                    stack[-1].add(NestedInteger(int(s[start : i + 1])))
            i += 1

        return stack.pop()


if __name__ == "__main__":
    t = Tester()
    s = "324"
    s = "[324]"
    s = "[456,[789]]"
    s = "[123,[456,[-789]]]"
    Solution().deserialize(s)
