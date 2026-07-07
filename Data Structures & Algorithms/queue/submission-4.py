class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None  # Faster for pop

class Deque:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def isEmpty(self) -> bool:
        return self.head.next == self.tail

    def append(self, value: int) -> None:
        p = self.tail.prev
        p.next = Node(value)
        p.next.prev = p
        p.next.next = self.tail
        self.tail.prev = p.next

    def appendleft(self, value: int) -> None:
        n = self.head.next
        n.prev = Node(value)
        n.prev.next = n
        n.prev.prev = self.head
        self.head.next = n.prev

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        res = self.tail.prev.value
        self.tail.prev = self.tail.prev.prev
        self.tail.prev.next = self.tail
        return res

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        res = self.head.next.value
        self.head.next = self.head.next.next
        self.head.next.prev = self.head
        return res
