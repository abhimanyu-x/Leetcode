class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
       k=[]
       for i in lists:
           curr=i
           while curr is not None:
            k.append(curr.val)
            curr=curr.next

       k.sort()
       dummy=ListNode(0)
       temp=dummy
       for i in k:
           temp.next=ListNode(i)
           temp=temp.next

       return dummy.next
       

        
        