# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        0 -> 1 -> 2 -> 3 -> None
        nxt = 1


        """
        prev = None
        while head:
            nxt = head.next
            head.next = prev
            prev = head
            if not nxt: break
            head = nxt
        
        return head