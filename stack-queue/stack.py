class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        if len(self.data) == 0:
            raise IndexError("Cannot pop from an empty stack")
        return self.data.pop()

    def peek(self):
        if len(self.data) == 0:
            raise IndexError("Cannot find latest element in an empty stack")
        return self.data[-1]
    def size(self):
        return len(self.data)

    def sum(self):
        return sum(self.data)