class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        # if self.minStack[0] > val:
        #     self.minStack.append(val)
        # else:
        #     self.minStack.append(self.minStack[0])
        
        if self.minStack:
            value = min(self.minStack[-1], val)
            self.minStack.append(value)
        else:
            self.minStack.append(val)

        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]

    # def __init__(self):
    #     self.stack = []
    #     self.minStack = []

    # def push(self, val: int) -> None:
    #     self.stack.append(val)
    #     val = min(val, self.minStack[-1] if self.minStack else val)
    #     self.minStack.append(val)

    # def pop(self) -> None:
    #     self.stack.pop()
    #     self.minStack.pop()

    # def top(self) -> int:
    #     return self.stack[-1]

    # def getMin(self) -> int:
    #     return self.minStack[-1]
