class ListNode:
    def __init__(self, val=0, next_node=None):
        self.val = val
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = ListNode(-1)  # dummy head
        self.tail = self.head
        self.length = 0

    def get(self, index: int) -> int:
        if index >= self.length:
            return -1
        node = self.head.next
        for _ in range(index):
            node = node.next
        return node.val

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val, self.head.next)
        self.head.next = new_node

        if self.length == 0:
            self.tail = new_node

        self.length += 1

    def insertTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next
        self.length += 1

    def remove(self, index: int) -> bool:
        if index >= self.length:
            return False

        prev = self.head  # dummy node before real head node, so it's -1 index-wisely
        for _ in range(index):
            prev = prev.next

        target = prev.next

        if target == self.tail:
            self.tail = prev

        prev.next = target.next
        self.length -= 1

        return True

    def getValues(self) -> List[int]:
        res = []
        curr = self.head.next

        while curr:
            res.append(curr.val)
            curr = curr.next

        return res