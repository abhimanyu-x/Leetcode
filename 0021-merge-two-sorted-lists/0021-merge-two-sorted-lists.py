# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        a=[]
        b=[]
        curr1=list1
        curr2=list2
        while curr1 is not None:
            a.append(curr1.val)
            curr1=curr1.next
        while curr2 is not None:
            b.append(curr2.val)
            curr2=curr2.next

        k=sorted(a+b)
        
        dummy=ListNode(0)
        temp=dummy
        for i in k:
            temp.next=ListNode(i)
            temp=temp.next

        return dummy.next