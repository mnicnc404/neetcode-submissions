class HashTable:
    
    def __init__(self, capacity: int):
        self.table = [[] for _ in range(capacity)]
        self.size = 0
        self.capacity = capacity

    def _hash(self, key):
        return key % self.capacity

    def insert(self, key: int, value: int) -> None:
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx][i] = (key, value)
                return
        self.table[idx].append((key, value))
        self.size += 1
        if self.size / self.capacity >= 0.5:
            self.resize()

    def get(self, key: int) -> int:
        idx = self._hash(key)
        for _, (k, v) in enumerate(self.table[idx]):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> bool:
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx].pop(i)
                self.size -= 1
                return True
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        old_table = self.table
        old_capacity = self.capacity
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        for outer in old_table:
            for k, v in outer:
                self.table[self._hash(k)].append((k, v))

