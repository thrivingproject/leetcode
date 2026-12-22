class MinStack:
    """This approach maintins two stacks. Main stack and min stack.
    min stack holds the current min in the main stack. It holds duplicates,
    which is intention. Imagine pushing 3,5,2. Min stack gets 3,3,2. After
    pop(), the min stack has 3,3 and main stack has 3,5. This is correct.
    For the next after the next pop, 3 is still the min, hence the reason
    it's there twice.
    """

    def __init__(self):
        self.min_stack = []
        self.stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.min_stack:
            self.min_stack.append(value)
        else:
            self.min_stack.append(min(value, self.min_stack[-1]))

    def pop(self) -> None:
        self.min_stack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
