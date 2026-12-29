# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
"""

1 2 3 4 
t l
  t   l
    tl

trail = head => 1
lead = head.next => 2
while lead and lead.next:
    if lead == trail: return True
    trail == trail.next 2 3
    lead = lead.next.next 4 3
"""
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        trail = head 
        lead = head
        while lead and lead.next:
            trail = trail.next
            lead = lead.next.next
            if lead == trail: return True
            
            
        return False