# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        k=[]
        curr=head
        while curr is not None:
            k.append(curr.val)
            curr=curr.next

        k[left-1:right]=k[left-1:right][::-1]

        dummy=ListNode(0)
        temp=dummy
        for i in k:
            temp.next=ListNode(i)
            temp=temp.next

        return dummy.next