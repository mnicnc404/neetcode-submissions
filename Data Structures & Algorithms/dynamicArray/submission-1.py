class DynamicArray:
    
    def __init__(self, capacity: int):
        self.l = 0
        self.capacity = capacity
        self.arr = [0] * capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.l == self.capacity:
            self.resize()
        self.arr[self.l] = n
        self.l += 1

    def popback(self) -> int:
        if self.l > 0:
            self.l -= 1
        return self.arr[self.l]

    def resize(self) -> None:
        self.capacity = 2 * self.capacity
        new_arr = [0] * self.capacity 
        
        # Copy elements to new_arr
        for i in range(self.l):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def getSize(self) -> int:
        return self.l
    
    def getCapacity(self) -> int:
        return self.capacity
