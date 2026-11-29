# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr=head
        k=[]
        while curr is not None:
            k.append(curr)
            curr=curr.next

        pos=len(k)//2
        return k[pos]