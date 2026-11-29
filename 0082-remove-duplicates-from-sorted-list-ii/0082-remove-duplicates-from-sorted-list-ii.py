# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        k=[]
        curr=head
        while curr is not None:
            k.append(curr.val)
            curr=curr.next

        for i in k.copy():
            if k.count(i)>1:
                while i in k:
                    k.remove(i)

        temp=ListNode(0)
        tail=temp
        for i in k:
            tail.next=ListNode(i)
            tail=tail.next

        return temp.next
