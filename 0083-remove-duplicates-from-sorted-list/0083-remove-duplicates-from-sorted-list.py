# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr=head
        while curr is not None and curr.next is not None:
            nxt=curr.next
            if curr.val==curr.next.val:
                curr.next=nxt.next
            else:
                curr=curr.next

        return head