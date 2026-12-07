class MinStack:

    def __init__(self):
        self.vals_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.vals_stack.append(val)

        if self.min_stack:
            new_min = min(self.min_stack[-1], val)
            self.min_stack.append(new_min)
        else:
            self.min_stack.append(val)

    def pop(self) -> None:
        self.vals_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.vals_stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
