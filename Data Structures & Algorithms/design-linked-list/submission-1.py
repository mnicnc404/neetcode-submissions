class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = Node(None)
        self.tail = Node(None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.len = 0

    def get(self, index: int) -> int:
        cur = self.head
        i = 0
        while cur and i <= index:
            cur = cur.next
            i += 1
        return cur.val if cur not in [None, self.head, self.tail] else -1

    def addAtHead(self, val: int) -> None:
        node = Node(val)
        ph = self.head.next
        node.next = ph
        ph.prev = node
        node.prev = self.head
        self.head.next = node
        self.len += 1

    def addAtTail(self, val: int) -> None:
        node = Node(val)
        pp = self.tail.prev
        node.next = self.tail
        node.prev = pp
        pp.next = node
        self.tail.prev = node
        self.len += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.len:
            return
        else:
            prev = self.head
            i = 0
            while prev and i < index:
                prev = prev.next
                i += 1
            cur = prev.next
            node = Node(val)
            prev.next = node
            node.prev = prev
            node.next = cur
            cur.prev = node
            self.len += 1

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.len:
            return
        else:
            prev = self.head
            i = 0
            while prev and i < index:
                prev = prev.next
                i += 1
            prev.next = prev.next.next
            prev.next.prev = prev
            self.len -= 1
            

            

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)