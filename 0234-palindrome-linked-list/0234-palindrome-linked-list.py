# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr=head
        a=[]
        while curr is not None:
            a.append(curr.val)
            curr=curr.next
        
        if a==a[::-1]:
            return True
        else:
            return False