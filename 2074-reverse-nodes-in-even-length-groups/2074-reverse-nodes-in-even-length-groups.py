# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseEvenLengthGroups(self, head: ListNode | None) -> ListNode | None:
        k=[]
        curr=head
        while curr is not None:
            k.append(curr.val)
            curr=curr.next

        for i in range(2,len(k)+1):
            start=(i*(i-1))//2
            end=min((i*(i+1))//2,len(k))
            if (end-start)%2==0:
                k[start:end]=k[start:end][::-1]

        dummy=ListNode(0)
        temp=dummy
        for i in k:
            temp.next=ListNode(i)
            temp=temp.next

        return dummy.next