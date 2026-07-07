class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    
    def __init__(self):
        self.root = None
        self.length = 0
    
    def get(self, index: int) -> int:
        if index >= self.length:
            return -1
        node = self.root
        for _ in range(index):
            node = node.next
        return node.val

    def insertHead(self, val: int) -> None:
        node = Node(val)
        node.next = self.root
        self.root = node
        self.length += 1

    def insertTail(self, val: int) -> None:
        if self.root is None:
            self.insertHead(val)
            return
        node = self.root
        while node.next is not None:
            node = node.next
        node.next = Node(val)
        self.length += 1

    def remove(self, index: int) -> bool:
        if index >= self.length:
            return False
        c = self.root
        p = None
        for _ in range(index):
            p = c
            c = c.next
        if c.next is None:
            if p is None:
                self.root = None
            else:
                p.next = None
        else:
            if p is None:
                self.root = c.next
            else:
                p.next = c.next
        del c
        self.length -= 1
        return True
        

    def getValues(self) -> List[int]:
        node = self.root
        res = []
        while node is not None:
            res.append(node.val)
            node = node.next
        return res
        
