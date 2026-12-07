# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        k=[]
        curr=head
        while curr is not None:
            k.append(curr.val)
            curr=curr.next

        k.pop(-n)
        dummy=ListNode(0)
        temp=dummy
        for i in k:
            temp.next=ListNode(i)
            temp=temp.next

        return dummy.next