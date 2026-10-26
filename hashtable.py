class HashTable:
    def __init__(self, capacity=10):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer")

        self.HashTable = [[] for _ in range(capacity)]
        self.count = 0

    def hash(self, x):
        if not isinstance(x, str):
            raise TypeError("Keys must be strings")

        # Polynomial hash code from Goodrich et al., "Data Structures and
        # Algorithms in Python", section 10.2.1. Multiplying by 33 at each step
        # makes the position of a character matter, so "ab" and "ba" differ.
        total = 0
        for character in x:
            total = (total * 33 + ord(character)) % len(self.HashTable)

        return total

    def insert(self, x):
        index = self.hash(x)
        bucket = self.HashTable[index]

        if x not in bucket:
            bucket.append(x)
            self.count += 1

    def size(self):
        return self.count
