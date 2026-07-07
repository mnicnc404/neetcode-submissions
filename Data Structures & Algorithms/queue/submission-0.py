class Deque:
    
    def __init__(self):
        self.q = []

    def isEmpty(self) -> bool:
        return not self.q

    def append(self, value: int) -> None:
        self.q.append(value)

    def appendleft(self, value: int) -> None:
        self.q.insert(0, value)

    def pop(self) -> int:
        if not self.q:
            return -1
        return self.q.pop()

    def popleft(self) -> int:
        if not self.q:
            return -1
        res = self.q[0]
        del self.q[0]
        return res
        
