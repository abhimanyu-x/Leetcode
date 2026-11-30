# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr=head
        v=set()
        while curr is not None:
            if curr in v:
                return True
            nxt=curr.next
            v.add(curr)
            curr=nxt

        return False