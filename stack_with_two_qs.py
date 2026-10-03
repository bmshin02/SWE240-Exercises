from queue import Queue

# https://www.youtube.com/watch?v=N7RykWhHogk

class StackWithTwoQs(Queue): 
    def __init__(self):
        self.queueOne = Queue()
        self.queueTwo = Queue()

    def is_empty(self):
        return self.queueOne.is_empty()

    def push(self, x):
        self.queueTwo.enqueue(x)
        while not self.is_empty():
            self.queueTwo.enqueue(self.queueOne.dequeue())

        temp_q = self.queueOne
        self.queueOne = self.queueTwo
        self.queueTwo = temp_q
            

    def pop(self):
        if (self.is_empty()):
            raise IndexError("Stack is empty")
        return self.queueOne.dequeue()

    def peek(self):
        if (self.is_empty()):
            raise IndexError("Stack is empty")
        return self.queueOne.poll()

    def size(self):
        return self.queueOne.size()