# this is actual soln, I just copied it by hand to make sure I go line-by-line
# very similar to ListNode problem and thinking in pointers

class Node:
    def __init__(self, value):
        self.value = value 
        self.next = None
        self.prev = None

class Deque:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def isEmpty(self) -> bool:
        # means the next item equals self.tail, which means nothing is in the node because if there was
        # something, self.tail would be skipped already because of next
        return self.head.next == self.tail

    # lots of Claude comments for append
    # - make it circular
    # - update pointers of nodes with circle in mind
    def append(self, value: int) -> None:
        new_node = Node(value)
        # new_node = [30], its next/prev are None for now
        
        last_node = self.tail.prev
        # tail.prev is [20], so last_node = [20]
        # State: [HEAD] <-> [10] <-> [20]    [30]    [TAIL]
        #                              ^                ^
        #                           last_node         tail (disconnected still)

        last_node.next = new_node
        # [20].next now points to [30]
        # State: [HEAD] <-> [10] <-> [20] -> [30]    [TAIL]

        new_node.prev = last_node        # <-- corrected line
        # [30].prev now points back to [20]
        # State: [HEAD] <-> [10] <-> [20] <-> [30]    [TAIL]

        new_node.next = self.tail
        # [30].next now points to TAIL
        # State: [HEAD] <-> [10] <-> [20] <-> [30] -> [TAIL]

        self.tail.prev = new_node
        # TAIL.prev now points back to [30]
        # State: [HEAD] <-> [10] <-> [20] <-> [30] <-> [TAIL]

    # just reverse append 
    def appendleft(self, value: int) -> None:
        new_node = Node(value)
        first_node = self.head.next # save first_node

        first_node.prev = new_node  # point to first_node
        new_node.next = first_node  # still same first_node that was saved, update pointer to point to new_node at start

        new_node.prev = self.head   # make new_node point to head
        self.head.next = new_node   # make head point to new_node

    # low half-assed learning the pop shit, learned enough ab visualizing pointers 
    # much easier to visualize these tho after drawing out the appends 
    
    def pop(self) -> int:
        if self.isEmpty():
            return -1
        last_node = self.tail.prev
        value = last_node.value
        prev_node = last_node.prev

        prev_node.next = self.tail
        self.tail.prev = prev_node

        return value

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        first_node = self.head.next
        value = first_node.value
        next_node = first_node.next

        self.head.next = next_node
        next_node.prev = self.head

        return value
