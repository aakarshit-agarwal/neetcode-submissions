class MinStack:

    def __init__(self):
        self.actual_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.actual_stack.append(val)
        self.min_stack.append(min(math.inf if len(self.min_stack) == 0 else self.min_stack[-1], val))

    def pop(self) -> None:
        self.actual_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.actual_stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
        
