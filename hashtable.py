class HashTable:
    def __init__(self, capacity=10):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer")

        self.HashTable = [[] for _ in range(capacity)]
        self.count = 0

    def hash(self, x):
        if not isinstance(x, str):
            raise TypeError("Keys must be strings")

        total = 0
        for character in x:
            total += ord(character)
            
        return total % len(self.HashTable)

    def insert(self, x):
        index = self.hash(x)
        bucket = self.HashTable[index]

        if x not in bucket:
            bucket.append(x)
            self.count += 1

    def size(self):
        return self.count
