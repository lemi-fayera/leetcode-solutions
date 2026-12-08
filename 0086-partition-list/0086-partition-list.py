# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        less_head = ListNode(0)
        greater_head = ListNode(0)

        # Tail pointers
        less = less_head
        greater = greater_head

        current = head

        while current:

            if current.val < x:
                less.next = current
                less = less.next

            else:
                greater.next = current
                greater = greater.next

            current = current.next

        # Important: terminate the greater list
        greater.next = None

        # Connect both lists
        less.next = greater_head.next

        return less_head.next
