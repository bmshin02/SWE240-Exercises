# Circular array queue based on ArrayQueue from Goodrich et al.,
# "Data Structures and Algorithms in Python", section 6.2.2.

class Queue:

    DEFAULT_CAPACITY = 10

    def __init__(self):
        self.data = [None] * Queue.DEFAULT_CAPACITY
        self.arr_size = 0
        self.front = 0

    def is_empty(self):
        return self.arr_size == 0

    def resize(self, cap):
        old = self.data
        self.data = [None] * cap
        walk = self.front   
        for k in range(self.size()):
            self.data[k] = old[walk] 
            walk = (1 + walk) % len(old)
        self.front = 0

    def enqueue(self, element):
        if self.size() == len(self.data):
            self.resize(2 * len(self.data))
        avail = (self.front + self.size()) % len(self.data)
        self.data[avail] = element
        self.arr_size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        element = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % len(self.data)
        self.arr_size -= 1 
        return element

    def poll(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.data[self.front]

    def size(self):
        return self.arr_size
