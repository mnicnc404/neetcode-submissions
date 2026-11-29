# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        if list1.val < list2.val:
            a, b = list1, list2
        else:
            a, b = list2, list1
        head = p = a
        a = a.next
        while a is not None and b is not None:
            if a.val < b.val:
                p.next = a
                p = a
                a = a.next
            else:
                p.next = b
                p = b
                b = b.next
        while a is not None:
            p.next = a
            p = a
            a = a.next
        while b is not None:
            p.next = b
            p = b
            b = b.next
        return head
        