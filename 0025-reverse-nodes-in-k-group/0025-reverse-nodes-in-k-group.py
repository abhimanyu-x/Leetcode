class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        x=[]
        curr=head
        while curr is not None:
            x.append(curr.val)
            curr=curr.next

        a=len(x)//k
        for i in range(a):
            start=i*k
            x[start:start+k]=x[start:start+k][::-1]
        dummy=ListNode(0)
        temp=dummy
        for i in x:
            temp.next=ListNode(i)
            temp=temp.next

        return dummy.next
