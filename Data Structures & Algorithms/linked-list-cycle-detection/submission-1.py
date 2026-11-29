# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = slow = head
        while fast is not None:
            try:
                fast = fast.next.next
                slow = slow.next
            except Exception:
                return False
            if slow == fast:
                return True
        return False
        