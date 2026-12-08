# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        a=[]
        b=[]
        curr1=l1
        curr2=l2
        while curr1 is not None:
            a.append(curr1.val)
            curr1=curr1.next
        while curr2 is not None:
            b.append(curr2.val)
            curr2=curr2.next

        c1=0
        c2=0
        for i in a[::-1]:
            c1=c1*10+i
        for i in b[::-1]:
            c2=c2*10+i

        k=str(c1+c2)
        out=[]
        for i in k[::-1]:
            out.append(int(i))

        dummy=ListNode(0)
        curr=dummy
        for i in out:
            curr.next=ListNode(i)
            curr=curr.next

        return dummy.next